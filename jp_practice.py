# ==============================================================================
# 🇯🇵 日文跟讀模組 — 英文全能練習系統 V2.9.601 起
# ==============================================================================
# 只有指定帳號（JP_USERS）和老師看得到；其他人不會讀取日文工作表。
# 資料：Google Sheets「日文句子」
#   題目ID｜劇名｜集｜段｜行號｜開始秒｜結束秒｜角色｜日文｜假名標註｜中文｜生字｜文法｜說明｜跟讀
#   假名標註：{漢字|かな}，例：{時刻|じこく}は６{時|じ}
# 每句：假名＋中文 → 🔊 AI 示範（正常／慢速）→ 🎙️ 錄音 → AI 評分 → 寫入作答紀錄（logs）
# ==============================================================================

import hashlib
import html
import io
import re
import time

import pandas as pd
import streamlit as st

# V2.9.606：評分加速——轉文字改用 gpt-4o-mini-transcribe（失敗才用 whisper-1）、錄音 16kHz、
#            跟讀畫面改成 st.fragment（錄音送出只重跑這一區）、先顯示分數再存錄音和寫紀錄
JP_VERSION = "2.9.606"
JP_USERS = {"0805"}            # 可以練日文的學生帳號（登入帳號，不含 EA）
JP_SHEET = "日文句子"
JP_VOICE = "nova"
JP_DASH_URL = "https://english-dashboard-nqgpt4hvsdivkmqvslhgbu.streamlit.app/"
JP_REPORT_TTL = 12 * 3600
JP_AUDIO_BUCKET = "dialog_audio"   # V2.9.604：錄音存在對話練習同一個 Supabase 儲存空間（jp/ 資料夾）


def audio_dir(name, qid):
    """V2.9.604：錄音資料夾 jp/<姓名雜湊>/<題目ID>（dashboard 用同樣規則找）"""
    h = hashlib.sha1(str(name or "").strip().encode("utf-8")).hexdigest()[:16]
    return f"jp/{h}/{qid}"


def _save_audio(ctx, qid, b):
    if not (b and qid and ctx.get("sb")):
        return ""
    path = f"{audio_dir(ctx.get('user_name'), qid)}/{ctx['now']().strftime('%Y%m%d%H%M%S')}.wav"
    try:
        ctx["sb"]().storage.from_(JP_AUDIO_BUCKET).upload(path, b, {"content-type": "audio/wav"})
        return path
    except Exception as e:
        st.session_state["jp_audio_err"] = f"錄音上傳失敗（分數仍會記錄）：{type(e).__name__}: {e}"
        return ""


def allowed(ctx) -> bool:
    uid = str(ctx.get("user_id", "") or "")
    return ctx.get("is_admin") or (uid[2:] if uid.startswith("EA") else uid) in JP_USERS


def _secret_any(k, node=None, depth=0):
    """先找最上層，再往 [區段] 裡找"""
    node = st.secrets if node is None else node
    try:
        if k in node:
            v = node[k]
            if not hasattr(v, "keys"):
                return str(v).strip().strip('"')
        if depth < 2:
            for kk in list(node.keys()):
                try:
                    sub = node[kk]
                except Exception:
                    continue
                if hasattr(sub, "keys"):
                    r = _secret_any(k, sub, depth + 1)
                    if r:
                        return r
    except Exception:
        pass
    return ""


def report_url(name):
    """V2.9.603：學生自己的學習報告連結（dashboard 家長連結同一種簽章，金鑰 PARENT_LINK_KEY，12 小時有效）"""
    import hashlib
    import hmac
    from urllib.parse import quote
    base = (_secret_any("DASHBOARD_URL") or JP_DASH_URL).rstrip("/") + "/"
    key = _secret_any("PARENT_LINK_KEY")
    if not key or not name:
        return base, False
    exp = int(time.time()) + JP_REPORT_TTL
    sig = hmac.new(key.encode(), f"P|{name}|{exp}".encode(), hashlib.sha256).hexdigest()[:32]
    return f"{base}?view_stu={quote(name)}&exp={exp}&sig={sig}", True


def _s(v):
    v = "" if v is None else str(v)
    return "" if v.lower() == "nan" else v.strip()


@st.cache_data(ttl=600, show_spinner=False)
def _load(_conn):
    try:
        df = _conn.read(worksheet=JP_SHEET, ttl=600).fillna("").astype(str).replace(r"\.0$", "", regex=True)
    except Exception:
        return pd.DataFrame()
    if df.empty or "日文" not in df.columns:
        return pd.DataFrame()
    df = df[df["日文"].str.strip() != ""].copy()
    for c in ("題目ID", "劇名", "集", "行號", "開始秒", "角色", "假名標註", "中文", "生字", "文法", "說明", "跟讀"):
        if c not in df.columns:
            df[c] = ""
    df["_ep"] = pd.to_numeric(df.get("集", 0), errors="coerce").fillna(0).astype(int)
    df["_ln"] = pd.to_numeric(df.get("行號", 0), errors="coerce").fillna(0).astype(int)
    return df.sort_values(["劇名", "_ep", "_ln"]).reset_index(drop=True)


_RB = re.compile(r"\{([^{}|]+)\|([^{}]+)\}")


def ruby_html(marked: str, show_kana=True) -> str:
    out, pos = [], 0
    for m in _RB.finditer(marked or ""):
        out.append(html.escape(marked[pos:m.start()]))
        b, r = html.escape(m.group(1)), html.escape(m.group(2))
        out.append(f"<ruby>{b}<rt>{r}</rt></ruby>" if show_kana else b)
        pos = m.end()
    out.append(html.escape((marked or "")[pos:]))
    return "".join(out)


def kana_reading(marked: str) -> str:
    """假名標註 → 全部用假名的讀法（評分時給 AI 參考）"""
    return _RB.sub(lambda m: m.group(2), marked or "")


def _mmss(sec):
    try:
        s = int(float(sec))
    except Exception:
        return ""
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


@st.cache_data(show_spinner=False, max_entries=300, ttl=86400)  # V2.9.607：上限 800→300、1 天過期
def _tts(text, speed):
    import openai
    cl = openai.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
    return cl.audio.speech.create(model="tts-1", voice=JP_VOICE, input=text, speed=speed).content


_PUNCT = re.compile(r"[\s、。，．,.!！?？「」『』（）()…・〜～ー―\-:：;；\"'“”‘’]")


def _score(audio_bytes, ja, kana):
    import openai
    cl = openai.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
    try:
        tr = cl.audio.transcriptions.create(model="gpt-4o-mini-transcribe", file=("audio.wav", io.BytesIO(audio_bytes), "audio/wav"), language="ja")
    except Exception:
        tr = cl.audio.transcriptions.create(model="whisper-1", file=("audio.wav", io.BytesIO(audio_bytes), "audio/wav"), language="ja")
    heard = (tr.text or "").strip()
    a, b = _PUNCT.sub("", ja), _PUNCT.sub("", heard)
    if b and (a == b or _PUNCT.sub("", kana) == b):
        return heard, 100
    resp = cl.chat.completions.create(
        model="gpt-4o-mini", max_tokens=10,
        messages=[{"role": "user", "content": (
            "You are a Japanese pronunciation evaluator for a beginner learner.\n"
            f"Target sentence: 「{ja}」\nReading in kana: 「{kana}」\n"
            f"Speech recognition heard: 「{heard}」\n"
            "Kanji vs kana spelling differences, punctuation and spaces do not matter; compare the sounds. "
            "Score how accurately and completely the learner said the target sentence, 0 to 100. "
            "Reply with ONLY a single integer.")}])
    raw = resp.choices[0].message.content.strip()
    return heard, max(0, min(100, int(re.sub(r"[^0-9]", "", raw) or "0")))


def _grade(score):
    if score is None:
        return "—"
    return "✅ 優秀" if score >= 90 else ("🟡 不錯" if score >= 70 else ("🟠 需加強" if score >= 50 else "❌ 再試試"))


# ------------------------------------------------------------------------------
# 入口：學生任務列表最上面
# ------------------------------------------------------------------------------
def render_entry(ctx):
    if not allowed(ctx):
        return
    run = st.session_state.get("jp_run")
    if run:
        _render_run(ctx, run)
        st.stop()
    df = _load(ctx["conn"])
    if not ctx.get("is_admin"):
        _url, _signed = report_url(str(ctx.get("user_name", "") or "").strip())
        st.link_button("📊 我的學習報告（日文跟讀紀錄）", _url, use_container_width=True)
        if not _signed:
            st.caption("開啟後請用自己的帳號密碼登入")
    with st.expander("🇯🇵 日文跟讀", expanded=not ctx.get("is_admin")):
        if df.empty:
            st.info(f"還沒有日文句子（題庫試算表要有「{JP_SHEET}」工作表）。")
            return
        dramas = list(dict.fromkeys(df["劇名"].tolist()))
        c1, c2 = st.columns(2)
        drama = c1.selectbox("劇名", dramas, key="jp_drama")
        dd = df[df["劇名"] == drama]
        eps = sorted(dd["_ep"].unique().tolist())
        ep = c2.selectbox("集數", eps, format_func=lambda e: f"第 {e} 集", key="jp_ep")
        de = dd[dd["_ep"] == ep].reset_index(drop=True)
        only_star = st.checkbox(f"只練 ⭐ 跟讀句（這集 {int((de['跟讀'] == 'Y').sum())} 句）", key="jp_star")
        if only_star:
            de = de[de["跟讀"] == "Y"].reset_index(drop=True)
        total = len(de)
        if not total:
            st.info("這一集沒有句子")
            return
        c3, c4 = st.columns(2)
        start = c3.number_input(f"從第幾句（共 {total} 句）", 1, total, 1, key=f"jp_start_{drama}_{ep}_{only_star}")
        cnt = c4.number_input("練幾句", 1, total, min(20, total), key="jp_cnt")
        sel = de.iloc[int(start) - 1:int(start) - 1 + int(cnt)]
        st.caption(f"第 {int(start)}～{int(start) + len(sel) - 1} 句，劇中 {_mmss(sel.iloc[0]['開始秒'])} 開始：{sel.iloc[0]['日文'][:30]}")
        if st.button("🚀 開始跟讀", type="primary", use_container_width=True, key="jp_go"):
            st.session_state["jp_run"] = {
                "rows": sel.to_dict("records"), "i": 0, "results": {}, "done": False,
                "task": f"🇯🇵 日文跟讀-{drama}-第{ep}集", "start_no": int(start), "t0": time.time(),
                "rid": int(time.time() * 1000),
                "start_at": ctx["now"]().strftime("%Y-%m-%d %H:%M:%S"),
            }
            st.rerun()


@st.fragment
def _render_run(ctx, run):
    rows = run["rows"]
    if run.get("done"):
        _render_summary(run)
        return
    i = run["i"]
    r = rows[i]
    st.markdown(f"### 🇯🇵 {html.escape(run['task'].replace('🇯🇵 日文跟讀-', ''))}　第 {i + 1} / {len(rows)} 句")
    meta = " ｜ ".join(x for x in [f"第 {run['start_no'] + i} 句", f"⏱️ 劇中 {_mmss(r.get('開始秒'))}",
                                    _s(r.get("角色")) and f"🗣️ {_s(r.get('角色'))}", "⭐ 跟讀句" if _s(r.get("跟讀")) == "Y" else ""] if x)
    st.caption(meta)

    o1, o2, o3 = st.columns(3)
    show_kana = o1.toggle("假名", value=True, key="jp_kana")
    show_zh = o2.toggle("中文", value=True, key="jp_zh")
    slow = o3.toggle("慢速示範", value=False, key="jp_slow")

    marked = _s(r.get("假名標註")) or _s(r.get("日文"))
    st.markdown(f"<div style='font-size:1.9rem;line-height:2.6;font-weight:600'>{ruby_html(marked, show_kana)}</div>", unsafe_allow_html=True)
    if show_zh and _s(r.get("中文")):
        st.markdown(f"<div style='font-size:1.1rem;color:var(--text-color,#555);opacity:.8'>{html.escape(_s(r.get('中文')))}</div>", unsafe_allow_html=True)

    ja = _s(r.get("日文"))
    speak = re.sub(r"[（(][^）)]*[）)]", "", ja).strip() or ja    # 括號裡的說明不唸
    try:
        st.audio(_tts(speak, 0.8 if slow else 1.0), format="audio/mp3")
    except Exception as e:
        st.caption(f"（示範語音暫時無法產生：{type(e).__name__}）")

    nkey = f"jp_rec_n_{i}"
    _rk = f"jp_rec_{run.get('rid', 0)}_{i}_{st.session_state.get(nkey, 0)}"
    try:
        rec = st.audio_input("🎙️ 錄音（聽完示範再唸一次）", key=_rk, sample_rate=16000)
    except TypeError:
        rec = st.audio_input("🎙️ 錄音（聽完示範再唸一次）", key=_rk)
    res = run["results"].get(i)
    pending = None
    if rec is not None:
        b = rec.getvalue() if hasattr(rec, "getvalue") else b""
        sig = (len(b), hash(b[:2000]))
        if b and (not res or res.get("sig") != sig):
            with st.spinner("🔄 評分中..."):
                try:
                    heard, score = _score(b, speak, kana_reading(marked))
                except Exception as e:
                    heard, score = f"（評分失敗：{type(e).__name__}）", None
            res = {"sig": sig, "heard": heard, "score": score, "ja": ja, "qid": _s(r.get("題目ID"))}
            run["results"][i] = res
            if score is not None:
                pending = (b, heard, score)
    if res:
        sc = res.get("score")
        (st.success if (sc or 0) >= 70 else st.warning)(f"{_grade(sc)}　{'' if sc is None else str(sc) + ' 分'}")
        st.caption(f"🤖 AI 聽到：{res.get('heard')}")
    # V2.9.606：分數先顯示，再存錄音、寫紀錄
    if pending:
        _save_audio(ctx, _s(r.get("題目ID")), pending[0])
        _log(ctx, run, r, pending[1], pending[2])
    if st.session_state.get("jp_audio_err"):
        st.caption("⚠️ " + st.session_state.pop("jp_audio_err"))

    with st.expander("📖 生字・文法・說明"):
        for lbl, col in (("🔤 生字", "生字"), ("📐 文法", "文法"), ("💡 說明", "說明")):
            v = _s(r.get(col))
            if v:
                st.markdown(f"**{lbl}**")
                st.markdown("\n".join(f"- {html.escape(x)}" for x in v.split("\n") if x.strip()))

    st.divider()
    n1, n2, n3, n4 = st.columns(4)
    if n1.button("⬅️ 上一句", disabled=i == 0, use_container_width=True, key="jp_prev"):
        run["i"] = i - 1
        st.rerun(scope="fragment")
    if n2.button("🔁 重錄", disabled=not res, use_container_width=True, key="jp_redo"):
        st.session_state[nkey] = st.session_state.get(nkey, 0) + 1
        run["results"].pop(i, None)
        st.rerun(scope="fragment")
    if i + 1 < len(rows):
        if n3.button("下一句 ➡️", type="primary", use_container_width=True, key="jp_next"):
            run["i"] = i + 1
            st.rerun(scope="fragment")
    else:
        if n3.button("✅ 完成", type="primary", use_container_width=True, key="jp_finish"):
            run["done"] = True
            st.rerun(scope="fragment")
    if n4.button("🏁 結束", use_container_width=True, key="jp_quit"):
        run["done"] = True
        st.rerun(scope="fragment")


def _log(ctx, run, r, heard, score):
    try:
        ctx["log"]({"時間": ctx["now"]().strftime("%Y-%m-%d %H:%M:%S"), "姓名": ctx["user_name"], "分組": ctx["group_id"],
                    "題目ID": _s(r.get("題目ID")) or "JP", "結果": "🎤 朗讀", "學生答案": heard, "分數": score,
                    "任務名稱": run["task"], "作答秒數": round(time.time() - run.get("t0", time.time())),
                    "練習方式": "🇯🇵 日文跟讀", "開始時間": run.get("start_at", "")})
        run["t0"] = time.time()
    except Exception as e:
        st.error(f"❌ 紀錄寫入失敗：{e}")


def _render_summary(run):
    st.markdown(f"### 🇯🇵 {html.escape(run['task'].replace('🇯🇵 日文跟讀-', ''))}　練習結果")
    res = run["results"]
    rows = [{"句": run["start_no"] + k, "日文": v["ja"], "分數": v["score"], "評語": _grade(v["score"]), "AI 聽到": v["heard"]}
            for k, v in sorted(res.items())]
    if rows:
        sc = [x["分數"] for x in rows if x["分數"] is not None]
        if sc:
            st.metric("平均分數", f"{sum(sc) / len(sc):.0f} 分", f"錄了 {len(sc)} / {len(run['rows'])} 句")
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    else:
        st.info("這次沒有錄音")
    if st.button("↩️ 回到選單", type="primary", key="jp_back"):
        st.session_state.pop("jp_run", None)
        st.rerun()
