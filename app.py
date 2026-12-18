# ==============================================================================
# 🧩 英文全能練習系統 (V2.9.602 - 任務題目列表與翻譯解析頁)
# ==============================================================================
# 🆕 2.9.602：日文跟讀紀錄附上練習方式「🇯🇵 日文跟讀」和開始時間（學習紀錄網站不再顯示「朗讀（推測）」）。
# 🆕 2.9.601：🇯🇵 日文跟讀（jp_practice.py）：只有帳號 0805 和老師看得到，讀「日文句子」工作表；
#              每句顯示假名＋中文、AI 示範（可慢速）、錄音評分，寫入作答紀錄。
# 🆕 2.9.600：單字重組作答結果（答對／答錯／時間到）不再重複顯示兩次。
# 🆕 2.9.599：拼單字-單字重組每題限時 120 秒（原本任務設定多為 60 秒、閒置 90 秒跳回），倒數每秒更新，時間到顯示答案並判 ❌；
#              指派表單預設也改 120 秒（老師設 0 = 不限照舊）。練習模式「🔁 再練習一次」會重新計時（閱讀 180 秒也是）。
# 🆕 2.9.598：閱讀題每一小題限時 180 秒（競賽模式除外），顯示「本題剩餘時間」倒數；時間到判為逾時（❌）並顯示答案。
#              老師另外設定的「每個題組作答時間」照舊同時計算。
# 🆕 2.9.597：用 LINE 內建瀏覽器（或小米瀏覽器）開啟時，最上面提醒「不能錄音，請用 Chrome 開啟」並附開啟按鈕。
# 🆕 2.9.596：任務列表「🔍 搜尋任務」的題型多一個「🗣️ 對話練習」（排第一個），對話練習任務名稱改成「[D編號] 🗣️ 對話練習-…」。
# 🆕 2.9.595：「✏️ 修改」也能改英文題目和選項（單選題目、閱讀題目＋選項A–D、重組／朗讀／聽力的英文句子、單字）。
# 🆕 2.9.594：題目列表的浮動視窗加「✏️ 修改」：老師可改中文翻譯／答案／解析（閱讀可改全文翻譯），直接寫回題庫試算表，並記在「題庫修改紀錄」分頁。
# 🆕 2.9.593：老師「📋 任務列表」也列出對話練習（[D編號] 對話-…），可搜尋、篩選、展開看學生練習筆數、刪除。
# 🆕 2.9.592：「📼 全部錄完一起評分」的紀錄帶上練習方式和開始時間（學習報告顯示成「📼 全部錄完一起評分」，不再是推測）。
# 🆕 2.9.591：朗讀任務分成「🎤 每題評分」「⏩ 每題評分-接續上次作答」「📼 全部錄完一起評分」「🏋️ 練習模式」，
#              結束後列出每題分數和 AI 聽到的內容（全部錄完一起評分：每題只錄音，最後同時送出評分）。
# 🆕 2.9.590：朗讀題「⚡ 快速答題」錄音後直接顯示分數和 AI 聽到的內容（不產生示範音檔），停在分數畫面，
#              學生自己選「下一題」或「🎙️ 重錄」；完全唸對直接 100 分不再問 AI；其他模式兩個示範音檔同時產生。
# 🆕 2.9.589：任務列表的老師分頁改成會記住的選擇鈕（刪除任務、翻頁後停在原本的老師，不再跳回第一位）。
# 🆕 2.9.588：題目列表的浮動視窗，閱讀題同一篇的題目一次列出（👉 標出點的那一題），上一／下一改成一次跳一篇。
# 🆕 2.9.587：題目列表改成獨立重跑（fragment）：點一題不再讓整個導師中心變灰重畫，浮動視窗馬上出現。
# 🆕 2.9.586：題目列表改成一次選一題，跳出浮動視窗看題目／翻譯／解析（可上一題／下一題）；選另一題直接換過去。
# 🆕 2.9.585：題目列表勾選後直接產生翻譯解析頁（不用再按按鈕）；閱讀題多一欄「文章」（第幾篇＋文章開頭），看得出哪幾題是同一個題組。
# 🆕 2.9.584：任務展開後、下載 PDF 前面加「📋 題目列表」（序號、題目、正確答案），勾選題目後產生完整題目／中文翻譯／解析頁，可下載 HTML 列印。
# 🆕 2.9.582：任務列表每一列加「🗑️」快速刪除（不用展開，要再按確定）；有篩選時可一次刪除篩選出來的全部任務。
# 🆕 2.9.581：任務列表搜尋加「⚙️ 題目範圍」（版本／單元／年度／冊編號／課編號＋學校、卷別，同單選題範圍的篩選方式），依任務的題目ID清單判斷。
# 🆕 2.9.580：任務列表「✖ 清除條件」確實把關鍵字欄清空（之前畫面上的字會殘留）。
# 🆕 2.9.579：導師中心「📋 任務列表」加「🔍 搜尋任務」：關鍵字（任務名稱／班級／學生／說明）＋班級、題型、狀態、日期篩選。
# 🆕 2.9.578：導師中心「📖 題目講解」的答題紀錄改成按「📥 載入答題紀錄」才讀（開導師中心不再下載全部 logs）。
# 🆕 2.9.558：對話練習加情境畫面（背景＋角色立繪）；dialog_practice.py 更新時自動重新載入（不用重開 App）。
# 🆕 2.9.557：對話練習紀錄寫入失敗時，錯誤訊息留在畫面上。
# 🆕 2.9.556：對話練習「指派班級（整班）」選項後面列出該班學生名字；設定 SQL 補上資料表讀寫規則（RLS）。
# 🆕 2.9.555：新增「🗣️ 對話練習」（程式在 dialog_practice.py）：一段對話換不同單字反覆練，每個單字一張圖卡。
#              學生：跟讀 → 看圖說 → 角色對話，每句可錄音、自己勾「說對了／再練」（不自動評分）。
#              老師（導師中心第 5 個分頁）：圖卡上傳／AI 產生、指派（選圖卡、輪數、關卡）、學生紀錄與抽聽錄音。
#              內建 D00 天氣示範；需先在 Supabase 執行一次設定 SQL（分頁內「⚙️ 設定說明」）。
# 🆕 2.9.554：老師出題的「🔢 題目數量」預設＝範圍內全部題數；改了版本／課等範圍後會自動跟著變成新的全部題數（自己改過的數字在範圍不變時保留）。
# 🆕 2.9.553：老師出題的「🔢 起始句編號」第一個選項改成「（不限）」並預設選它（不從某句開始裁切）。
# 🆕 2.9.552：老師出題的「難度」篩選改成可複選（空白 = 不限），重組／單選／朗讀／拼單字／閱讀單句都一樣。
# 🆕 2.9.550：學生任務列表不再顯示完成統計（總題數／已完成／全部完成），任務可反覆練習測驗；
#              新增「⏩ 快速作答-接續上一次作答」：自動從這個任務上次最後作答的下一題開始，不用記題號。
# 🆕 2.9.549：學生任務列表與複習只讀「自己的」作答紀錄（Supabase 依姓名篩選），
#              不再每分鐘下載全班全部 logs（約 10 萬筆、上百次請求），登入後任務列表載入大幅加快；
#              寫入新紀錄後自動重新讀取，完成進度即時更新。
# 🆕 2.9.548：手機版的單選／閱讀選項也自動換行完整顯示（手機版面的按鈕樣式不再蓋掉換行設定，選項左右留白加大）。
# 🆕 2.9.547：單選題的選項內容太長時也自動換成多列完整顯示（不再被「…」截斷），選項文字靠左對齊。
# 🆕 2.9.546：閱讀單句的選項內容太長時自動換成多列完整顯示（不再被「…」截斷），選項文字靠左對齊。
# 🆕 2.9.545：閱讀單句題上方新增「🔠 字體大小」（A− / A / A＋ / A＋＋），放大文章、題目、選項與解析；
#              手機上無法用手指放大時使用，選一次後整次作答都沿用。
# 🆕 2.9.544：閱讀題組的小題不再顯示單題 90 秒倒數、也不會因閒置 90 秒跳回任務列表；
#              只依老師設定的「每個題組作答時間」計時。
# 🆕 2.9.543：指派單選題可設定「每題作答時間」、閱讀單句可設定「每個題組作答時間」（0 = 不限）。
#              設定附在任務「單字設定」欄後段（#mc=秒#rm=秒），不需更動 Supabase。
#              作答時顯示倒數；時間到自動判為逾時（❌），閱讀題組時間到後同篇其餘小題也直接逾時。
#              練習模式、競賽模式不限時。
# 🆕 2.9.542：單選、閱讀單句新增「卷別」欄（校用卷 A/B/C 卷，原本誤放在「難度」欄）；
#              出題範圍可依卷別複選篩選，任務名稱在「課」後面標出卷別，閱讀題組標題顯示卷別。
# 🆕 2.9.541：登入頁帳號／密碼欄關閉瀏覽器自動完成，不再帶出之前登入過的帳號密碼。
# 📌 版本編號 (VERSION): 2.9.539
# 📅 更新日期: 2026-10-27
# 🆕 2.9.539：閱讀單句「圖片」欄可直接填檔名，從 Drive「0000-閱讀圖片」資料夾讀圖
#              （用服務帳號讀取，圖片不必公開）；仍相容 Drive 連結、檔案 ID、http 網址。
# 🆕 2.9.538：手機作答改善——文字全面放大；作答時並排按鈕不再疊成一欄
#              （字母池一列 8 個、螢幕鍵盤照鍵盤排 3 列、重組單字一列 3 個、聽力重組一列 4 個），
#              手機上鍵盤模式不自動點選輸入框（避免系統鍵盤跳出推走畫面）。
#              電腦作答時限制內容寬度、稍微放大文字。登入頁預設改為「電腦/平板」。
# 🆕 2.9.537：登入頁直接選「📱 手機／💻 電腦平板」，登入後套用對應版面；
#              手機版縮小邊距與標題、加大按鈕；選擇記在網址（?device=），下次預設同一個。
# 🆕 2.9.536：指派任務的單選題、閱讀單句題範圍新增「學校」複選篩選（空白 = 全部），
#              選了學校時任務名稱會在「課」後面列出學校（超過 3 校寫「等N校」）。
# 🆕 2.9.535：快速答題遇到閱讀單句題不自動跳題，停下來顯示對錯、解析、翻譯，
#              按「下一題」才前進（其他題型照舊自動跳題）。
# 🆕 2.9.534 閱讀題組：
#   18. [功能] 閱讀單句支援考古題閱讀測驗題組：
#              文章框固定高度可捲動；電腦/平板左文右題，手機上下排。
#              「答案」欄可放 HTML（表格、對話泡泡），純文字照樣換行。
#              新增「圖片」欄（Drive 分享連結或檔案 ID），用 st.image 顯示，可全螢幕放大。
#              新增「題組」欄，同題組顯示「本篇第 k/n 題」，且選項不打亂、照原卷順序。
#              作答後在選項上標出正解與學生的選擇，並顯示「翻譯」欄。
# 🛠️ 修復重點：
#    1. [核心] set_page_config 移至最頂部，避免潛在初始化錯誤。
#    2. [資料] conn.create() → append 邏輯，logs/assignments 不再被覆蓋。
#    3. [功能] 單選題補上選項文字 (選項A/B/C/D 欄位)。
#    4. [穩定] 句編號 int() 轉換改用 pd.to_numeric 加保護。
#    5. [效能] load_dynamic_data 加上 @st.cache_data(ttl=10)。
#    6. [穩定] 資料載入失敗時提早 st.stop()，避免後續 None 崩潰。
#    8. [修復] 指派任務載入單選題時（考古題-H/K/N 等版本），
#              df_mcq concat 前補上 _type='mcq'，確保答題頁正確
#              識別為單選題型並切出 (A)(B)(C)(D) 選項按鈕。
#    9. [UI] 學生答題模式選項簡化：移除「測驗-繼續未完成部分」與
#              「測驗-從第幾題開始」，預設改為「⚡ 快速答題」。
#              （含「再次練習」的 retry radio 同步移除）
#   10. [修復] 再次測驗載入題目前強制清除 load_core_data 快取，
#              避免 df_q/df_mcq 殘留上一個任務的資料導致 ID 比對失敗。
#   11. [邏輯] 移除所有答題模式中「答錯重複出題」機制，答錯不再
#              把題目加到 quiz_list 末尾重考。
#   12. [UI] 移除側欄「榮譽榜」與「更新排行榜」功能。
#   16. [功能] 拼單字新增「🇨🇳 英選中」答題模式：顯示英文單字，
#              產生4個中文選項（含正解+3個混淆選項）。混淆選項
#              優先抽同單元，不足擴大到同版本，再不足擴大全部題庫。
#   17. [重構] 「英選中」從拆字母/鍵盤的輸入模式 radio 中獨立出來，
#              改為與⚡快速答題、🏋️練習模式同層級的獨立答題模式選項，
#              只在拼單字任務的模式選單中出現。
#   13. [UI] 指派任務篩選條件（版本/單元/年度/冊編號/課編號）改為
#              multiselect 複選，空白 = 全部適用，可同時選多個值。
#              適用題型：重組、單選、朗讀、拼單字。
#   14. [功能] 拼單字任務新增兩種答題模式：
#              ⌨️ 多次打字練習：設定目標正確次數（預設3次），達標才跳下題；
#              🔊 多次撥放：男聲TTS自動撥放，設定每題次數（預設5）與
#              全部循環次數（預設2），自動跳題循環。
#              🎤 跟著唸 改名為 🎤 跟著唸和錄音。
#   15. [UI] 所有答題模式新增「結束題號」輸入欄（0 = 到最後），
#              與起始題號並列，開始時自動裁切 quiz_list 範圍。
# 🆕 新增功能：
#    7. [Box B] 新增「📖 題目講解」tab：篩選學生與題目範圍、顯示各學生
#              最近答案、老師可輸入講解備註、點選完成後寫入 logs (結果='📖 講解')。
# ==============================================================================

import streamlit as st
import pandas as pd
import random
import re
import requests
from datetime import datetime, timedelta
from streamlit_gsheets import GSheetsConnection
from supabase import create_client, Client
try:
    import dialog_practice as dlgp   # V2.9.555 對話練習；模組出錯時其他功能照常
    _DLG_ERR = ""
except Exception as _e_dlg:
    dlgp = None
    _DLG_ERR = f"{type(_e_dlg).__name__}: {_e_dlg}"
# V2.9.558：Streamlit 重跑時不會重新 import 已載入的模組；dialog_practice.py 檔案有變就重新載入
if dlgp is not None:
    try:
        import importlib as _imp_dlg, os as _os_dlg
        _dlg_mt = _os_dlg.path.getmtime(dlgp.__file__)
        if getattr(dlgp, "_loaded_mtime", None) != _dlg_mt:   # 第一次也重載，確保不是舊版
            dlgp = _imp_dlg.reload(dlgp)
        dlgp._loaded_mtime = _dlg_mt
    except Exception as _e_dlg2:
        _DLG_ERR = f"{type(_e_dlg2).__name__}: {_e_dlg2}"

try:
    import jp_practice as jpp   # V2.9.601 日文跟讀；模組出錯時其他功能照常
    import importlib as _imp_jp, os as _os_jp
    _jp_mt = _os_jp.path.getmtime(jpp.__file__)
    if getattr(jpp, "_loaded_mtime", None) != _jp_mt:
        jpp = _imp_jp.reload(jpp)
    jpp._loaded_mtime = _jp_mt
except Exception as _e_jp0:
    jpp = None

# V2.9.605：拆字母／螢幕鍵盤改用 st.fragment + on_click，點一個字母只重畫字母區（原本每點一下整頁重跑兩次，很慢）
# V2.9.616：老師側邊欄記憶體下面列出在線人名（每 30 秒更新）
# V2.9.615：記憶體（真正原因）——學生每開始一次任務就重新下載整個題庫，每位學生開著的分頁各抓著一份舊題庫，一節課累積幾十份 → 改成題目都在就直接用、題庫內容沒變就沿用同一份
# V2.9.614：記憶體——明細加上「還留著的舊畫面執行」數量、表格真正不同的份數、是誰抓著它們
# V2.9.613：記憶體——明細加上各快取大小、存活的表格數量；導師中心任務列表快取不再每次多存一份
# V2.9.612：記憶體——每 5 分鐘在伺服器紀錄寫「每位學生佔多少、最大的是哪幾項、媒體檔多少」找出元兇
# V2.9.611：記憶體——競賽結束／競賽結果只讀這次競賽題目的紀錄（原本每次下載全班全部紀錄）、背景每 15 秒把釋放的記憶體還給系統、限制記憶體分區數、記憶體突增時在伺服器紀錄寫下是哪些畫面
# V2.9.610：老師側邊欄的記憶體顯示每 30 秒自動更新
# V2.9.609：記憶體——每位學生的作答紀錄只保留最新一份（原本每答一題就多存一份）、複習頁紀錄改用表格存、複習語音最多留 12 個
# V2.9.608：記憶體——題庫、任務、紀錄改成全部學生共用一份（原本每次點擊都複製一份整個題庫給每位學生），並定期把釋放的記憶體還給系統
# V2.9.607：記憶體——每 5 分鐘在伺服器紀錄寫記憶體用量和在線人數（老師側邊欄也顯示）、換題時清掉其他題目的語音、快取加數量上限
# V2.9.617：記憶體明細（掃全部物件）只在沒人在線時寫——有人在線時跑會讓所有人卡住幾十秒
# V2.9.618：舊執行（已被同分頁新執行取代、或分頁已關）裡的表格每分鐘清掉，舊版題庫不再一直留在記憶體
# V2.9.619：閱讀題每篇第 1 小題限時放寬到 300 秒（要先讀完整篇文章；沒有題組的題目也算第 1 題），其他小題維持 180 秒
# V2.9.620：學生登入後側邊欄和任務列表上方有「📊 我的學習報告」按鈕（免密碼、約 12 小時有效，過期回來再點一次）
# V2.9.621：登入頁加大標題「✏️ 英文練習系統」和說明（學生常和學習報告搞混），登入框標題改成「練習系統登入」
# V2.9.622：限時倒數改在瀏覽器裡跑，不再每秒在伺服器重跑（學生按 Enter 碰到重跑時答案被吃掉、輸入格不見）
# V2.9.623：快速答題／英選中答完後，等自動跳題的那一秒先顯示「➡️ 下一題」按鈕（萬一沒有自動跳題，學生可以自己按）
# V2.9.624：單字、文法（單選）任務題目順序打亂（每次開始換順序；接續上一次作答會還原同一個順序）
# V2.9.625：文法單選題目也打亂順序（V2.9.624 把題型 mcq 當成別的題型，沒有打亂）
# V2.9.626：拼單字鍵盤模式跳到下一題後，游標自動放進輸入格，學生可以直接打字
# V2.9.627：閱讀題答完看解析時，限時倒數暫停（題組整篇的計時也暫停），按下一題才繼續
# V2.9.628：學生任務列表依題型分組加標題（拼單字、單選、閱讀…），同題型再依版本、年度、冊、課排序
# V2.9.629：按「開始」載入題目加快——題目ID整批組好（原本逐列組整個題庫，還做兩次，學生等不及連按會更慢）
# V2.9.630：學生任務列表的任務預設收合，點任務名稱才展開作答方式
# V2.9.631：導師中心「📋 任務列表」先列出題型分類（預設收合），點分類才列出任務；搜尋時自動展開
# V2.9.632：每天凌晨 3:00 自動重新啟動（釋放記憶體）；登入頁註明凌晨 3:00 系統維修
# V2.9.633：競賽、聽力、復習模式、老師頁面產生題目ID改快（逐列 apply → _rowmap），避免一人開始任務拖慢全部人
# V2.9.634：單選題只有 (A)(B)(C) 三個選項時，(C) 原本切不出來、只顯示兩個選項，改好
# V2.9.635：單選題選項打亂時，解析上方列出原題和原選項順序（標出正確答案），解析的選項代號才對得上
VERSION = "2.9.635"

def _dlg_ctx():
    """V2.9.555：給對話練習模組的共用資料"""
    return {
        "conn": conn, "sb": get_supabase, "df_s": df_s,
        "user_name": st.session_state.get("user_name", ""),
        "user_id": st.session_state.get("user_id", ""),
        "group_id": st.session_state.get("group_id", ""),
        "is_admin": is_admin(st.session_state.get("group_id", "")),
        "is_phone": st.session_state.get("mcq_cols", 2) == 1,
        "today": get_now().date(),
    }

def _my_report_url():
    """V2.9.620：學生自己的學習報告免密碼連結（和家長連結同一種簽章，金鑰 PARENT_LINK_KEY，約 12 小時有效；by=stu 讓學習報告記成學生自己開的）"""
    import hashlib as _hl, hmac as _hm, time as _tm
    from urllib.parse import quote as _q
    def _sec(k):
        try:
            if k in st.secrets and not hasattr(st.secrets[k], "keys"):
                return str(st.secrets[k]).strip().strip('"')
            for _kk in list(st.secrets.keys()):
                _sub = st.secrets[_kk]
                if hasattr(_sub, "keys") and k in _sub and not hasattr(_sub[k], "keys"):
                    return str(_sub[k]).strip().strip('"')
        except Exception:
            pass
        return ""
    _name = str(st.session_state.get("user_name", "") or "").strip()
    _base = (_sec("DASHBOARD_URL") or "https://english-dashboard-nqgpt4hvsdivkmqvslhgbu.streamlit.app/").rstrip("/") + "/"
    _key = _sec("PARENT_LINK_KEY")
    if not (_name and _key):
        return _base
    _exp = (int(_tm.time()) // 3600 + 13) * 3600   # 整點對齊，同一小時內連結不變
    _sig = _hm.new(_key.encode(), f"P|{_name}|{_exp}".encode(), _hl.sha256).hexdigest()[:32]
    return f"{_base}?view_stu={_q(_name)}&exp={_exp}&sig={_sig}&by=stu"

def _my_report_button(key):
    """V2.9.620：📊 我的學習報告（只給學生；開新分頁）"""
    try:
        if is_admin(st.session_state.get("group_id", "")):
            return
        st.link_button("📊 我的學習報告", _my_report_url(), use_container_width=True,
                       help="不用輸入帳號密碼；連結約 12 小時有效，過期了回到這裡再點一次")
    except Exception:
        pass

def _qc_default(key, total):
    """V2.9.554：題目數量預設＝全部；範圍題數變了就重設成新的全部題數"""
    _tk = "_qcTot_" + key
    if key not in st.session_state or st.session_state.get(_tk) != total:
        st.session_state[key] = int(total)
        st.session_state[_tk] = total

# ==============================================================================
# ✅ 修復 1：set_page_config 必須是第一個 Streamlit 呼叫
# ==============================================================================
st.set_page_config(page_title=f"英文練習系統 V{VERSION}", layout="wide")

# V2.9.611：glibc 預設每個執行緒各開一個記憶體分區，學生一多，釋放的記憶體散在各區還不回系統 → 最多 2 區
try:
    import ctypes as _ct_arena
    _ct_arena.CDLL("libc.so.6").mallopt(-8, 2)  # M_ARENA_MAX = -8
except Exception:
    pass

# V2.9.607：記憶體監看（Streamlit 免費方案約 1GB，超過會被直接關掉、紀錄裡沒有錯誤訊息）
def _mem_mb():
    try:
        with open("/proc/self/status") as _f:
            for _ln in _f:
                if _ln.startswith("VmRSS:"):
                    return round(int(_ln.split()[1]) / 1024)
    except Exception:
        return None
    return None

def _mem_sessions():
    try:
        from streamlit.runtime import get_instance as _gi
        return len(_gi()._session_mgr.list_active_sessions())
    except Exception:
        return None

def _online_names():
    """V2.9.616：在線的人（每個開著的分頁一個）；同一人開多個分頁顯示 ×N，還沒登入的另外計數"""
    _names, _anon = {}, 0
    try:
        from streamlit.runtime import get_instance as _gi
        for _si in list(_gi()._session_mgr.list_active_sessions()):
            try:
                _ss = _si.session.session_state
                _n = str(_ss["user_name"]).strip() if "user_name" in _ss else ""
            except Exception:
                _n = ""
            if _n:
                _names[_n] = _names.get(_n, 0) + 1
            else:
                _anon += 1
    except Exception:
        pass
    return _names, _anon

# V2.9.618：每次整頁執行的命名空間（globals）登記到所屬分頁；分頁有了更新的執行或已經關掉，
#            就把舊那份裡的表格拿掉（題庫改過後，舊版題庫原本一直被舊執行抓著，記憶體越積越多）
@st.cache_resource
def _ns_registry():
    import threading
    return {"lock": threading.Lock(), "by_sid": {}, "scrubbed": 0}

def _ns_track():
    try:
        try:
            from streamlit.runtime.scriptrunner import get_script_run_ctx as _grc
        except Exception:
            from streamlit.runtime.scriptrunner_utils.script_run_context import get_script_run_ctx as _grc
        _sid = getattr(_grc(), "session_id", None)
        if not _sid:
            return
        _g = globals()
        _r = _ns_registry()
        with _r["lock"]:
            _l = _r["by_sid"].setdefault(_sid, [])
            if not any(x is _g for x in _l):
                _l.append(_g)
    except Exception:
        pass

def _ns_has_df(v):
    try:
        if isinstance(v, (pd.DataFrame, pd.Series)):
            return True
        if isinstance(v, (tuple, list)):
            return any(isinstance(x, (pd.DataFrame, pd.Series)) for x in v[:30])
        if isinstance(v, dict):
            return any(isinstance(x, (pd.DataFrame, pd.Series)) for x in list(v.values())[:60])
    except Exception:
        pass
    return False

def _ns_sweep():
    """背景執行緒每分鐘呼叫：分頁已有更新執行的舊命名空間、已關掉分頁的命名空間 → 拿掉裡面的表格"""
    from streamlit.runtime import get_instance as _gi
    _mgr = _gi()._session_mgr
    _ls = getattr(_mgr, "list_sessions", None) or _mgr.list_active_sessions
    _alive = {s.session.id for s in list(_ls())}
    _r = _ns_registry()
    _old = []
    with _r["lock"]:
        for _sid, _l in list(_r["by_sid"].items()):
            if _sid in _alive:
                _old += _l[:-1]
                _r["by_sid"][_sid] = _l[-1:]
            else:
                _old += _l
                del _r["by_sid"][_sid]
        _keep = {id(x) for _l in _r["by_sid"].values() for x in _l}
    for _ns in _old:
        if id(_ns) in _keep:
            continue
        for _k in [k for k, v in list(_ns.items()) if not str(k).startswith("__") and _ns_has_df(v)]:
            _ns.pop(_k, None)
        _r["scrubbed"] += 1

def _ns_stats():
    try:
        _r = _ns_registry()
        return f"舊執行已清{_r['scrubbed']}份/追蹤{sum(len(l) for l in list(_r['by_sid'].values()))}份"
    except Exception:
        return ""

_ns_track()  # V2.9.618

# V2.9.632：每天凌晨 3:00（台灣時間）自動重新啟動一次（不管有沒有人在線），把程式累積留著的記憶體全部還給系統，效果和 Reboot 一樣。
#        做法：背景執行緒看時間，到了就用同一個指令把自己整個換成新的程式（os.execv，同一個容器、同一個網址）；
#        /tmp 放當天記號，避免同一天重複做；紀錄裡會有一行 [RESTART]
def _auto_restart_start():
    import threading
    if any(t.name == "auto-restart" and t.is_alive() for t in threading.enumerate()):
        return
    def _loop():
        import time as _tm, os as _os, sys as _sys
        from datetime import datetime as _dt
        from zoneinfo import ZoneInfo as _ZI
        while True:
            _tm.sleep(20)
            try:
                _n = _dt.now(_ZI("Asia/Taipei"))
                if _n.hour != 3 or _n.minute >= 15:
                    continue
                _mk = f"/tmp/_auto_restart_{_n.strftime('%Y%m%d')}"
                if _os.path.exists(_mk):
                    continue
                with open(_mk, "w") as _f:
                    _f.write(_n.isoformat())
                with open("/proc/self/cmdline", "rb") as _f:
                    _args = [a.decode() for a in _f.read().split(b"\0") if a]
                print(f"[RESTART] {_n.strftime('%m-%d %H:%M:%S')} 凌晨定時重新啟動 rss={_mem_mb()}MB "
                      f"sessions={_mem_sessions()} cmd={' '.join(_args[:4])}", flush=True)
                _sys.stdout.flush()
                _sys.stderr.flush()
                _os.execv(_sys.executable, [_sys.executable] + _args[1:])
            except Exception as _e:
                try:
                    print(f"[RESTART] 失敗：{_e!r}", flush=True)
                except Exception:
                    pass
    threading.Thread(target=_loop, daemon=True, name="auto-restart").start()

_auto_restart_start()

@st.cache_resource
def _mem_state():
    return {"last": 0.0}

def _mem_log():
    try:
        import time as _tm
        _s = _mem_state()
        if _tm.time() - _s["last"] >= 300:
            _s["last"] = _tm.time()
            _before = _mem_mb()
            try:  # V2.9.608：把已釋放的記憶體還給系統（Linux glibc）
                import gc as _gc, ctypes as _ct
                _gc.collect()
                _ct.CDLL("libc.so.6").malloc_trim(0)
            except Exception:
                pass
            print(f"[MEM] {get_now().strftime('%m-%d %H:%M')} rss={_before}MB→{_mem_mb()}MB sessions={_mem_sessions()} {_ns_stats()}", flush=True)
    except Exception:
        pass

# V2.9.611：記下最近每次畫面執行（誰、哪個模式、哪個任務、當下記憶體），記憶體突增時印出來找原因
@st.cache_resource
def _mem_runs():
    import collections
    return collections.deque(maxlen=60)

def _mem_note_run():
    try:
        import time as _tm
        _ss = st.session_state
        _mem_runs().append((_tm.time(), str(_ss.get("user_name", "?"))[:4], str(_ss.get("view_mode", "")),
                            str(_ss.get("current_task_name", "") or "")[:16],
                            "答題中" if _ss.get("quiz_loaded") else "", _mem_mb()))
    except Exception:
        pass

@st.cache_resource
def _mem_watchdog():
    """V2.9.611：背景每 15 秒看一次記憶體：超過 450MB 就把釋放的還給系統；突增 80MB 以上或超過 650MB 時寫紀錄"""
    import threading, time as _tm, ctypes as _ct
    try:
        _libc = _ct.CDLL("libc.so.6")
    except Exception:
        _libc = None
    _runs = _mem_runs()  # 在主執行緒先取好，背景執行緒不直接呼叫 Streamlit 快取
    _clears = []
    for _fn in ("_load_logs_cached", "_load_logs_for_qids"):
        try:
            _clears.append(globals()[_fn].clear)
        except Exception:
            pass
    def _loop():
        _prev, _last_print, _last_clear = (_mem_mb() or 0), 0.0, _tm.time()
        _last_sweep = _tm.time()
        while True:
            _tm.sleep(15)
            try:
                _now = _tm.time()
                if _now - _last_sweep >= 60:  # V2.9.618
                    _last_sweep = _now
                    try:
                        _ns_sweep()
                    except Exception:
                        pass
                if _now - _last_clear >= 180:  # 全班紀錄快取 3 分鐘清一次（不然下載過一次就一直留在記憶體）
                    _last_clear = _now
                    for _c in _clears:
                        try:
                            _c()
                        except Exception:
                            pass
                _r = _mem_mb() or 0
                if _r >= 450 and _libc is not None:
                    _libc.malloc_trim(0)
                _r2 = _mem_mb() or 0
                if _r2 - _prev >= 80 or (_r2 >= 650 and _now - _last_print >= 60):
                    _rs = [x for x in list(_runs) if _now - x[0] <= 45]
                    _desc = "；".join(f"{x[1]}/{x[2]}/{x[3]}{x[4]}@{x[5]}" for x in _rs[-10:])
                    print(f"[MEM] {get_now().strftime('%m-%d %H:%M:%S')} 突增/偏高 前次{_prev}→{_r}→整理後{_r2}MB "
                          f"sessions={_mem_sessions()} 最近畫面：{_desc}", flush=True)
                    _last_print = _now
                _prev = _r2
            except Exception:
                pass
    threading.Thread(target=_loop, daemon=True, name="mem-watchdog").start()
    return True

def _mem_deep(o, _d=0, _seen=None):
    """V2.9.612：估計一個物件（含裡面的東西）佔多少 bytes"""
    import sys
    if _seen is None:
        _seen = set()
    if id(o) in _seen:
        return 0
    _seen.add(id(o))
    try:
        if isinstance(o, pd.DataFrame):
            return int(o.memory_usage(deep=True).sum())
        if isinstance(o, pd.Series):
            return int(o.memory_usage(deep=True))
        _s = sys.getsizeof(o)
        if _d >= 5:
            return _s
        if isinstance(o, dict):
            return _s + sum(_mem_deep(k, _d + 1, _seen) + _mem_deep(v, _d + 1, _seen) for k, v in list(o.items()))
        if isinstance(o, (list, tuple, set, frozenset)):
            return _s + sum(_mem_deep(x, _d + 1, _seen) for x in list(o))
        return _s
    except Exception:
        return 0

def _mem_breakdown(_mls):
    """V2.9.612：每位在線的人 session 佔多少、前三大項；媒體檔、個人紀錄快取"""
    _out = []
    _MB = 1048576
    try:
        from streamlit.runtime import get_instance as _gi
        _rt = _gi()
        _sess = []
        for _si in list(_rt._session_mgr.list_active_sessions()):
            try:
                _d = dict(_si.session.session_state.filtered_state)
                _sz = sorted(((k, _mem_deep(v)) for k, v in _d.items()), key=lambda x: -x[1])
                _sess.append((sum(s for _, s in _sz), str(_d.get("user_name", "?"))[:4], len(_d), _sz[:3]))
            except Exception:
                pass
        _sess.sort(key=lambda x: -x[0])
        _out.append(f"狀態合計{sum(x[0] for x in _sess) // _MB}MB/{len(_sess)}人")
        _out.append("；".join(f"{n}:{t // _MB}MB/{c}項({','.join(f'{k}={s // 1024}K' for k, s in top)})"
                             for t, n, c, top in _sess[:8]))
        try:
            _fs = _rt.media_file_mgr._storage._files_by_id
            _out.append(f"媒體檔{sum(len(getattr(f, 'content', b'') or b'') for f in list(_fs.values())) // _MB}MB/{len(_fs)}個")
        except Exception:
            pass
        try:
            _out.append(f"訊息快取{len(_rt._message_cache._entries)}個")
        except Exception:
            pass
        try:
            _ent = list(_mls["d"].values())
            _out.append(f"個人紀錄快取{sum(_mem_deep(e[2]) for e in _ent) // _MB}MB/{len(_ent)}人")
        except Exception:
            pass
        # V2.9.613：各快取大小（Streamlit 自己的統計）
        try:
            _agg = {}
            for _cs in list(_rt.stats_mgr.get_stats()):
                _nm = f"{getattr(_cs, 'category_name', '?')}:{getattr(_cs, 'cache_name', '')}".replace("st_", "")
                _agg[_nm] = _agg.get(_nm, 0) + int(getattr(_cs, 'byte_length', 0) or 0)
            _top = sorted(_agg.items(), key=lambda x: -x[1])[:8]
            _out.append("快取：" + ",".join(f"{k.split('.')[-1][:28]}={v // _MB}MB" for k, v in _top))
        except Exception as _e2:
            _out.append(f"快取統計失敗:{type(_e2).__name__}")
        # V2.9.613：目前還活著的 DataFrame 數量與大小（看有沒有沒被釋放的表格）
        try:
            import gc as _gc
            _n, _b, _big = 0, 0, []
            for _o in _gc.get_objects():
                if type(_o) is pd.DataFrame:
                    _n += 1
                    try:
                        _sz = int(_o.memory_usage(deep=False).sum())
                    except Exception:
                        _sz = 0
                    _b += _sz
                    _big.append((_sz, len(_o), len(_o.columns)))
            _big.sort(reverse=True)
            _out.append(f"表格{_n}個/{_b // _MB}MB(最大:{','.join(f'{r}x{c}' for _, r, c in _big[:5])})")
            _out.append(f"物件{len(_gc.get_objects())}個")
        except Exception:
            pass
        # V2.9.614：還活著的「整頁執行」命名空間（每次畫面執行一份；理論上只該留幾份）
        try:
            import gc as _gc, collections as _col
            _objs = _gc.get_objects()
            _ns = [o for o in _objs if type(o) is dict and "VERSION" in o and "_mem_breakdown" in o and "df_mcq" in o]
            _out.append(f"舊執行{len(_ns)}份")
            # 真正不同的表格份數（用第一欄的底層記憶體判斷）
            _roots = _col.Counter()
            _shape = {}
            for o in _objs:
                if type(o) is pd.DataFrame and len(o) >= 1000:
                    try:
                        _a = o._mgr.arrays[0]
                        _a = getattr(_a, "_ndarray", None) if getattr(_a, "_ndarray", None) is not None else getattr(_a, "_pa_array", _a)
                        while getattr(_a, "base", None) is not None:
                            _a = _a.base
                        _roots[id(_a)] += 1
                        _shape[id(_a)] = f"{len(o)}x{len(o.columns)}"
                    except Exception:
                        pass
            _out.append(f"大表格真正{len(_roots)}份(" + ",".join(f"{_shape[k]}共用{v}" for k, v in _roots.most_common(6)) + ")")
            # 抓著命名空間的是什麼
            if _ns:
                _rt_types = _col.Counter()
                for _d in _ns[:30]:
                    for _r in _gc.get_referrers(_d):
                        if _r is _objs or _r is _ns:
                            continue
                        _t = type(_r).__name__
                        if _t == "function":
                            _t = "fn:" + getattr(_r, "__name__", "?")
                        _rt_types[_t] += 1
                _out.append("抓著舊執行：" + ",".join(f"{k}={v}" for k, v in _rt_types.most_common(10)))
            del _objs, _ns
        except Exception as _e3:
            _out.append(f"命名空間統計失敗:{type(_e3).__name__}")
    except Exception as _e:
        _out.append(f"明細失敗:{_e}")
    return " ".join(_out)

@st.cache_resource
def _mem_detail_watch():
    """V2.9.612：記憶體 600MB 以上時，每 5 分鐘寫一行明細（V2.9.614：改了內容要重開執行緒）"""
    import threading, time as _tm
    _mls = _my_logs_store()
    def _loop():
        _wait = 60  # 第一次 1 分鐘後就寫，之後每 5 分鐘
        while True:
            _tm.sleep(_wait)
            _wait = 300
            try:
                if (_mem_mb() or 0) >= 600 and _mem_sessions() == 0:  # V2.9.617
                    print(f"[MEM明細] {get_now().strftime('%m-%d %H:%M')} rss={_mem_mb()}MB {_mem_breakdown(_mls)}", flush=True)
            except Exception:
                pass
    threading.Thread(target=_loop, daemon=True, name="mem-detail").start()
    return True

# V2.9.597：LINE 內建瀏覽器／小米瀏覽器常常拿不到麥克風 → 最上面提醒改用 Chrome
_APP_URL = "https://english-quiz-qwpqeydstnnysd5dny8imx.streamlit.app/"
try:
    _ua0 = str(st.context.headers.get("User-Agent", "") or "")
except Exception:
    _ua0 = ""
if re.search(r"\bLine/\d", _ua0):
    _w1, _w2 = st.columns([3, 1])
    _w1.warning("⚠️ 你現在是在 **LINE 裡面** 開啟，**錄音（朗讀、對話練習）可能不能用**。"
                "請按右邊按鈕，或按右上角「⋮」→「用預設瀏覽器開啟」，改用 Chrome 開啟。")
    _w2.link_button("🌐 用瀏覽器開啟", _APP_URL + "?openExternalBrowser=1", use_container_width=True)
elif re.search(r"MiuiBrowser|XiaoMi/", _ua0):
    st.warning("⚠️ 小米瀏覽器可能不能錄音（朗讀、對話練習）。如果按錄音沒有反應，請改用 **Chrome** 開啟這個網址。")

# ------------------------------------------------------------------------------
# 📦 【盒子 A：系統核心 (時區與基礎邏輯)】
# ------------------------------------------------------------------------------
def get_now():
    """物理鎖定台灣時間 (GMT+8)"""
    return datetime.utcnow() + timedelta(hours=8)

def standardize(v):
    """ID 標準化"""
    val = str(v).split('.')[0].strip()
    return val.zfill(4) if val.isdigit() else val

def clean_string_for_compare(s):
    """標點忽略比對邏輯 (含括號相容)"""
    s = str(s)
    s = s.replace("\u2018", "'").replace("\u2019", "'")  # 彎引號→直引號
    s = re.sub(r'\s+', '', s)          # 去除所有空白（含全形空格、換行、Tab）
    s = re.sub(r'[.,?!:;()\-]', '', s) # 去除標點
    return s.lower().strip()

def show_version_caption():
    """全域版號顯示組件"""
    st.caption(f"🚀 系統版本：Ver {VERSION} | 🌍 台灣時間鎖定 (GMT+8)")

def is_admin(group_id):
    """ADMIN 和 TEACHER 都有管理後台權限"""
    return group_id in ("ADMIN", "TEACHER")

# 初始化 Session State
st.session_state.setdefault('range_confirmed', False)
st.session_state.setdefault('quiz_loaded', False)
st.session_state.setdefault('ans', [])
st.session_state.setdefault('used_history', [])
st.session_state.setdefault('show_analysis', False)

# 建立 GSheets 連線
conn = st.connection("gsheets", type=GSheetsConnection)

# V2.9.608：st.cache_data 每次呼叫都會「複製一份」給呼叫者 → 每位學生每次點擊都複製整個題庫，
#           十幾人同時練習記憶體就衝破 1GB 被關掉。改用 st.cache_resource 全部共用一份，
#           再回傳淺複製（pandas 3 copy-on-write：呼叫端加欄位或修改都不會影響共用的那份，幾乎不佔記憶體）。
def _shallow(x):
    if isinstance(x, pd.DataFrame):
        return x.copy(deep=False)
    if isinstance(x, tuple):
        return tuple(_shallow(i) for i in x)
    return x

def _cap_ss_audio(key, keep=12):
    """V2.9.609：複習頁的語音（base64）最多留最近 12 個，避免越翻越多"""
    _o = st.session_state.setdefault("_rv_audio_order", [])
    if key in _o:
        _o.remove(key)
    _o.append(key)
    while len(_o) > keep:
        st.session_state.pop(_o.pop(0), None)

@st.cache_resource
def _reuse_store():
    import threading
    return {"lock": threading.Lock(), "d": {}, "t": 0.0}

def _df_same(a, b):
    try:
        return (isinstance(a, pd.DataFrame) and isinstance(b, pd.DataFrame) and a.shape == b.shape
                and list(a.columns) == list(b.columns) and a.equals(b))
    except Exception:
        return False

def _reuse_if_same(name, new):
    """V2.9.615：重新讀進來的題庫和上一份一模一樣，就繼續用上一份（不然每讀一次就多一份留在記憶體）"""
    _s = _reuse_store()
    with _s["lock"]:
        _old = _s["d"].get(name)
        if isinstance(new, tuple) and isinstance(_old, tuple) and len(new) == len(_old):
            _out = tuple(o if _df_same(o, n) else n for o, n in zip(_old, new))
        elif _df_same(_old, new):
            _out = _old
        else:
            _out = new
        _s["d"][name] = _out
        return _out

def _shared_cache(ttl, max_entries=None, reuse=False):
    def _deco(fn):
        if reuse:  # V2.9.615
            import functools
            @functools.wraps(fn)
            def _fn_reuse(*a, **k):
                return _reuse_if_same(fn.__qualname__ + repr(a) + repr(sorted(k.items())), fn(*a, **k))
            _cached = st.cache_resource(ttl=ttl, max_entries=max_entries, show_spinner=False)(_fn_reuse)
        else:
            _cached = st.cache_resource(ttl=ttl, max_entries=max_entries, show_spinner=False)(fn)
        def _w(*a, **k):
            return _shallow(_cached(*a, **k))
        _w.clear = _cached.clear
        _w.__name__ = fn.__name__
        _w.__doc__ = fn.__doc__
        return _w
    return _deco

@_shared_cache(ttl=600, reuse=True)  # 靜態資料快取 10 分鐘（題庫/學生帳號不常變動）
def load_students_only():
    """只載入學生帳號（登入驗證用），速度快"""
    try:
        return conn.read(worksheet="students", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
    except:
        return pd.DataFrame()

@_shared_cache(ttl=600, reuse=True)
def load_core_data():
    """高優先級：重組 + 單選（答題最常用）"""
    try:
        df_q = conn.read(worksheet="重組", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
    except:
        df_q = pd.DataFrame()
    try:
        df_mcq = conn.read(worksheet="單選", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
    except:
        df_mcq = pd.DataFrame()
    df_s = load_students_only()
    return df_q, df_s, df_mcq

@_shared_cache(ttl=600, reuse=True)
def load_extended_data():
    """中優先級：朗讀 + 拼單字 + 閱讀單句"""
    try:
        df_r = conn.read(worksheet="朗讀", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
    except:
        df_r = pd.DataFrame()
    try:
        df_v = conn.read(worksheet="拼單字", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
    except:
        df_v = pd.DataFrame()
    try:
        df_rm = conn.read(worksheet="閱讀單句", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
        df_rm['_type'] = 'reading_mcq'
    except:
        df_rm = pd.DataFrame()
    return df_r, df_v, df_rm

@_shared_cache(ttl=600, reuse=True)
def load_listening_data():
    """低優先級：聽力音標 + 聽力句子重組"""
    try:
        df_lp = conn.read(worksheet="聽力音標", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
        if 'KK符號' in df_lp.columns:
            df_lp['KK符號'] = df_lp['KK符號'].str.strip().str.strip('[]').str.strip()
    except:
        df_lp = pd.DataFrame()
    try:
        df_ls = conn.read(worksheet="聽力句子重組", ttl=600).fillna("").astype(str).replace(r'\.0$', '', regex=True)
    except:
        df_ls = pd.DataFrame()
    return df_lp, df_ls

def _bank_ids(df):
    """V2.9.615：題庫每題的題目ID（版本_年度_冊編號_單元_課編號_句編號）"""
    try:
        _cols = ['版本', '年度', '冊編號', '單元', '課編號', '句編號']
        if df is None or df.empty or not all(c in df.columns for c in _cols):
            return set()
        _s = df[_cols[0]].astype(str)
        for _c in _cols[1:]:
            _s = _s + '_' + df[_c].astype(str)
        return set(_s)
    except Exception:
        return set()

def _qids(df, pfx=""):
    """V2.9.629：整張表的題目ID（版本_年度_冊編號_單元_課編號_句編號），和逐列 apply 的結果相同但快很多"""
    _c = [df[c].tolist() if c in df.columns else [""] * len(df) for c in ("版本", "年度", "冊編號", "單元", "課編號", "句編號")]
    return [f"{pfx}{a}_{b}_{c}_{d}_{e}_{g}" for a, b, c, d, e, g in zip(*_c)]

def _rowmap(df, fn):
    """V2.9.633：逐列算值，結果和 df.apply(fn, axis=1) 相同；先整張轉成 dict 再算，大題庫快幾十倍
    （原本每列都建一個 Series，學生開始任務、競賽、聽力、復習時整張題庫跑一次，會把全部人的畫面一起拖慢）"""
    return [fn(r) for r in df.to_dict("records")]

def _core_for_ids(ids=None):
    """V2.9.615：任務的題目都在目前題庫裡就直接用；有找不到的題目才重新讀一次題庫（最多每 5 分鐘一次）"""
    df_q, df_s, df_mcq = load_core_data()
    try:
        import time as _tm
        _need = {str(i).strip() for i in (ids or [])
                 if str(i).strip() and not str(i).strip().startswith(('V_', 'R_', 'RM_', 'LP_', 'LS_'))}
        if _need and not _need <= (_bank_ids(df_q) | _bank_ids(df_mcq)):
            _s = _reuse_store()
            if _tm.time() - _s.get("t", 0.0) >= 300:
                _s["t"] = _tm.time()
                load_core_data.clear()
                df_q, df_s, df_mcq = load_core_data()
    except Exception:
        pass
    return df_q, df_s, df_mcq

def load_static_data():
    """整合全部（相容舊版呼叫）"""
    df_q, df_s, df_mcq      = load_core_data()
    df_r, df_v, df_rm        = load_extended_data()
    df_lp, df_ls             = load_listening_data()
    return df_q, df_s, df_r, df_v, df_rm, df_mcq, df_lp, df_ls

# ==============================================================================
# Supabase 客戶端
# ==============================================================================
@st.cache_resource
def get_supabase() -> Client:
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

# 欄位對應：Supabase英文 ↔ 程式中文
LOGS_COLS = {
    "created_at": "時間", "name": "姓名", "group_id": "分組",
    "question_id": "題目ID", "result": "結果",
    "student_answer": "學生答案", "score": "分數", "task_name": "任務名稱"
}
ASSIGN_COLS = {
    "created_at": "建立時間", "task_name": "任務名稱",
    "target_group": "對象班級", "assigned_students": "指派學生",
    "student_count": "指派人數", "content": "內容",
    "description": "任務說明", "question_count": "題目數",
    "question_ids": "題目ID清單", "start_date": "開始日期",
    "end_date": "結束日期", "ref_students": "參考學生",
    "status": "狀態", "task_type": "類型", "task_id": "任務編號",
    "vocab_cfg": "單字設定"
}


def _sort_task_names(names):
    """依序號後的名稱排序任務清單（移除 [Txxxxxxxx] 前綴後排列）"""
    def _key(n):
        return re.sub(r'^\[T\d+\]\s*', '', str(n)).strip().lower()
    return sorted(names, key=_key)

# V2.9.628：學生任務列表的題型標題與順序
_TASK_HEADS = ["🔤 拼單字", "✅ 單選", "📖 閱讀", "🧩 重組", "🎧 聽力音標", "🎧 聽力重組", "🎤 朗讀", "📚 綜合", "🏆 競賽"]
_TASK_KIND_HEAD = {"拼單字": 0, "單字": 0, "單選": 1, "閱讀單句": 2, "閱讀": 2, "重組": 3,
                   "聽力音標": 4, "聽力重組": 5, "朗讀": 6, "混合": 7, "混合任務": 7, "集合任務": 7,
                   "競賽": 8, "競賽模式": 8}

def _task_head_no(name, ttype=""):
    """任務屬於哪個題型標題（_TASK_HEADS 的序號）"""
    t = str(ttype or "").strip()
    if t in ("競賽", "混合"):
        return _TASK_KIND_HEAD[t]
    first = re.sub(r'^\[T\d+\]\s*', '', str(name)).split('-')[0].strip()
    return _TASK_KIND_HEAD.get(first, _TASK_KIND_HEAD.get(t, 7))

def _task_nat(v):
    """自然排序：課2 在課10 前面；中括號、引號不算"""
    s = re.sub(r"[\[\]'\"\s]+", " ", str(v or "")).strip().lower()
    return tuple((0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.findall(r'[0-9]+|[^0-9]+', s))

def _task_sort_key(name, ttype=""):
    """題型 → 版本 → 年度 → 冊 → 課 → 單元 → 起始題 → 名稱"""
    n = re.sub(r'^\[T\d+\]\s*', '', str(name)).strip()
    head = _task_head_no(name, ttype)
    g = re.match(r'^[^-]+-(.*?)-?(\[[^\]]*\]|[^-\[\]]*)年-冊(.*?)-課(.*?)(?=-|$)(.*)$', n)
    if not g:
        return (head, 1, (), (), (), (), (), (), _task_nat(n))
    mid, year, book, rest = g.group(1), g.group(2), g.group(3), g.group(4) + g.group(5)
    if ']-[' in mid:
        unit, ver = mid.split(']-[', 1)
    elif mid.startswith('[') or '-' not in mid:
        unit, ver = '', mid
    else:
        unit, ver = mid.split('-', 1)
    b = re.match(r'^(\[[^\]]*\][^-]*|[^-]*)(.*)$', rest)
    s = re.search(r'-起始(\d+)', b.group(2))
    return (head, 0, _task_nat(ver), _task_nat(year), _task_nat(book), _task_nat(b.group(1)),
            _task_nat(unit), _task_nat(s.group(1) if s else ''), _task_nat(n))

def _get_ls_qid(row):
    """產生聽力句子重組題目ID：LS_版本_年度_冊編號_單元_課編號_句編號"""
    return f"LS_{row.get('版本','')}_{row.get('年度','')}_{row.get('冊編號','')}_{row.get('單元','')}_{row.get('課編號','')}_{row.get('句編號','')}"

def _ls_split_words(sentence):
    """將英文句子拆成單字清單（保留數字、字母、縮寫）"""
    import re as _re_ls
    words = _re_ls.findall(r"[A-Za-z0-9]+(?:['\u2018\u2019][A-Za-z0-9]+)*", sentence)
    return words

def _get_lp_qid(row):
    """產生聽力音標題目ID：LP_{版本}_{單元編號}_{組編號}_{符號編號}"""
    return f"LP_{row.get('版本','')}_{row.get('單元編號','')}_{row.get('組編號','')}_{row.get('符號編號','')}"

def _get_lp_distractors(df_lp, correct_row, n=3):
    """依編號相近原則取 n 個干擾選項"""
    correct_num = int(str(correct_row.get('總編號', '0')).split('-')[0]) if str(correct_row.get('總編號','')).split('-')[0].isdigit() else 0
    correct_sym = str(correct_row.get('KK符號', ''))
    others = df_lp[df_lp['KK符號'] != correct_sym].copy()
    if others.empty:
        return []
    # 計算與正確答案的編號距離
    def _num(r):
        try:
            return int(str(r.get('總編號', '0')).split('-')[0])
        except:
            return 999
    others['_dist'] = _rowmap(others, lambda r: abs(_num(r) - correct_num))
    others = others.sort_values('_dist').drop_duplicates('KK符號')
    return others.head(n).to_dict('records')


    """依序號後的名稱排序任務清單（移除 [Txxxxxxxx] 前綴後排列）"""
    import re as _re_sort
    def _sort_key(n):
        return _re_sort.sub(r'^\[T\d+\]\s*', '', str(n)).strip().lower()
    return sorted(names, key=_sort_key)


def _clean_vocab(w):
    """去除空格、標點、統一大寫，只保留字母，用於拼單字比對"""
    import re as _re_v
    return _re_v.sub(r'[^A-Za-z]', '', str(w)).upper()

def _to_cn(df: pd.DataFrame, col_map: dict) -> pd.DataFrame:
    """把 Supabase 英文欄位名轉回程式用的中文欄位名"""
    return df.rename(columns=col_map)

def _to_en_logs(row: dict) -> dict:
    """把中文欄位的 log 資料轉成英文欄位"""
    d = {
        "created_at":     str(row.get("時間", "")),
        "name":           str(row.get("姓名", "")),
        "group_id":       str(row.get("分組", "")),
        "question_id":    str(row.get("題目ID", "")),
        "result":         str(row.get("結果", "")),
        "student_answer": str(row.get("學生答案", "") or ""),
        "score":          str(row.get("分數", "") or ""),
        "task_name":      str(row.get("任務名稱", "") or ""),
        "elapsed_sec":    row.get("作答秒數", None),
    }
    # V2.9.540：學生自己作答的紀錄附上「練習方式」與「本次作答開始時間」
    try:
        _ss = st.session_state
        if _ss.get("quiz_loaded") and str(row.get("姓名", "")) == str(_ss.get("user_name", "")):
            _ensure_practice_session()
            if _ss.get("_ps_start"):
                d["practice_mode"] = str(_ss.get("_ps_mode", ""))
                d["session_start"] = str(_ss.get("_ps_start", ""))
    except Exception:
        pass
    return d

def _current_practice_mode() -> str:
    """依目前 session 的模式旗標回傳練習方式名稱"""
    _ss = st.session_state
    if _ss.get("race_mode"):     return "🏆 競賽"
    if _ss.get("practice_mode"): return "🏋️ 練習模式"
    if _ss.get("shadow_mode"):   return "🎤 跟著唸和錄音"
    if _ss.get("typing_mode"):   return "⌨️ 多次打字練習"
    if _ss.get("replay_mode"):   return "🔊 多次撥放"
    if _ss.get("ec_mode"):       return "🇨🇳 英選中"
    if _ss.get("rd_batch_mode"): return "📼 全部錄完一起評分"   # V2.9.592
    return "⚡ 快速答題"

def _ensure_practice_session():
    """每次按下開始（quiz_list 換成新的一份）就記下開始時間與練習方式"""
    _ss = st.session_state
    _ql = _ss.get("quiz_list")
    if not _ss.get("quiz_loaded") or _ql is None:
        return
    _sig = f"{id(_ql)}|{_ss.get('current_task_name', '')}"
    if _ss.get("_ps_sig") != _sig:
        _ss["_ps_sig"]   = _sig
        _ss["_ps_start"] = get_now().strftime("%Y-%m-%d %H:%M:%S")
        _ss["_ps_mode"]  = _current_practice_mode()

_LOG_EXTRA_COLS = ("practice_mode", "session_start")

def _insert_log(sb, en_row: dict):
    """寫入 logs；若 Supabase 尚未新增 practice_mode / session_start 欄位，自動改用舊欄位寫入"""
    if st.session_state.get("_log_extra_unsupported"):
        en_row = {k: v for k, v in en_row.items() if k not in _LOG_EXTRA_COLS}
    # V2.9.549：寫入後讓「我的紀錄」快取失效（只影響這位學生）
    st.session_state["_my_logs_ver"] = st.session_state.get("_my_logs_ver", 0) + 1
    try:
        return sb.table("logs").insert(en_row).execute()
    except Exception as e:
        if any(k in en_row for k in _LOG_EXTRA_COLS) and any(k in str(e) for k in _LOG_EXTRA_COLS):
            st.session_state["_log_extra_unsupported"] = True
            slim = {k: v for k, v in en_row.items() if k not in _LOG_EXTRA_COLS}
            return sb.table("logs").insert(slim).execute()
        raise

# V2.9.543：單選／閱讀作答時間（存在任務「單字設定」欄後段：拼單字設定#mc=秒#rm=秒）
def _vcfg_base(s) -> str:
    """取出「單字設定」前段（拼單字用），去掉 #mc= / #rm= 限時設定"""
    return str(s or "").split("#")[0]

def _task_time_limits(task_key) -> tuple:
    """回傳 (單選每題秒數, 閱讀每題組秒數)；0 = 不限"""
    mc = rm = 0
    try:
        key = str(task_key or "").strip()
        if not key:
            return (0, 0)
        df = load_assignments()
        if df is None or df.empty or "單字設定" not in df.columns:
            return (0, 0)
        hit = pd.DataFrame()
        if "任務編號" in df.columns:
            hit = df[df["任務編號"].astype(str).str.strip() == key]
        if hit.empty and "任務名稱" in df.columns:
            hit = df[df["任務名稱"].astype(str).str.contains(f"[{key}]", regex=False)]
        if hit.empty:
            return (0, 0)
        for part in str(hit.iloc[0]["單字設定"] or "").split("#")[1:]:
            k, _, v = part.partition("=")
            try:
                n = max(0, int(float(v)))
            except Exception:
                continue
            if k.strip() == "mc":
                mc = n
            elif k.strip() == "rm":
                rm = n
    except Exception:
        pass
    return (mc, rm)

RM_Q_LIMIT = 180   # V2.9.598：閱讀題每一小題限時（秒）
RM_Q_FIRST_LIMIT = 300   # V2.9.619：每篇第 1 小題（要先讀完整篇）
VT_Q_LIMIT = 120   # V2.9.599：拼單字-單字重組每題限時（秒）

def _qt_timer(scope: str, limit: int, label: str = "剩餘時間") -> bool:
    """限時倒數：回傳 True 表示時間已到。scope 相同的題目共用同一個計時（閱讀題組）"""
    import time as _t
    _ss = st.session_state
    if not limit or limit <= 0:
        return False
    dl = _ss.setdefault("_qt_deadlines", {})
    k = f"{_ss.get('_ps_sig', '')}|{scope}"
    if k not in dl:
        dl[k] = _t.time() + int(limit)
    deadline = dl[k]
    if _ss.get("show_analysis"):
        return False
    if _t.time() >= deadline:
        return True

    # V2.9.622：倒數改在瀏覽器裡跑（原本 st.fragment(run_every=1) 每秒在伺服器重跑一次，
    # 學生按 Enter 剛好碰到這一秒的重跑時，答案會被吃掉＝「輸入格不見了／答案送不出去」）。
    # 時間到時由瀏覽器按一下隱藏的按鈕，整頁重跑一次，上面的 deadline 檢查就會判定逾時。
    import re as _re_qt, json as _js_qt
    import streamlit.components.v1 as _cv_qt
    remain = max(0.0, deadline - _t.time())
    _bk = "qtgo_" + _re_qt.sub(r"[^0-9A-Za-z_]", "_", k)[-60:]
    st.markdown(f"<style>.st-key-{_bk}{{display:none !important}}</style>", unsafe_allow_html=True)
    st.button("⏰", key=_bk)
    _cv_qt.html(
        "<div id='t' style=\"font-family:sans-serif;font-size:1.05rem;font-weight:600\"></div><script>"
        f"var end=Date.now()+{remain:.3f}*1000+600,lbl={_js_qt.dumps(label)},fired=false;"
        "function tick(){var r=Math.max(0,Math.ceil((end-Date.now())/1000)),m=Math.floor(r/60),s=r%60;"
        "var el=document.getElementById('t');el.style.color=r<=10?'#d93025':'#31333F';"
        "el.textContent='⏱️ '+lbl+'：'+(m?m+' 分 '+(s<10?'0':'')+s+' 秒':s+' 秒');"
        "if(r<=0&&!fired){fired=true;try{var b=window.parent.document.querySelector("
        f"'.st-key-{_bk} button');if(b)b.click();}}catch(e){{}}}}"
        "if(!fired)setTimeout(tick,250);}tick();</script>",
        height=32,
    )
    return False

def _log_timeout(q: dict, limit: int):
    """時間到：寫一筆 ❌ 逾時紀錄"""
    try:
        _insert_log(get_supabase(), _to_en_logs({
            "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
            "姓名":    st.session_state.user_name,
            "分組":    st.session_state.group_id,
            "題目ID":  q.get('題目ID', 'N/A'),
            "結果":    "❌",
            "學生答案": "⏰ 逾時未作答",
            "分數":    "",
            "任務名稱": st.session_state.get("current_task_name", ""),
            "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time())),
        }))
        st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
    except Exception as e:
        st.error(f"❌ 寫入失敗：{e}")

def _to_en_assign(row: dict) -> dict:
    """把中文欄位的 assignment 資料轉成英文欄位"""
    return {
        "created_at":        str(row.get("建立時間", "")),
        "task_name":         str(row.get("任務名稱", "")),
        "task_id":           str(row.get("任務編號", "") or ""),
        "target_group":      str(row.get("對象班級", "")),
        "assigned_students": str(row.get("指派學生", "")),
        "student_count":     str(row.get("指派人數", "")),
        "content":           str(row.get("內容", "")),
        "description":       str(row.get("任務說明", "")),
        "question_count":    str(row.get("題目數", "")),
        "question_ids":      str(row.get("題目ID清單", "")),
        "start_date":        str(row.get("開始日期", "")),
        "end_date":          str(row.get("結束日期", "")),
        "ref_students":      str(row.get("參考學生", "")),
        "status":            str(row.get("狀態", "")),
        "task_type":         str(row.get("類型", "")),
        "vocab_cfg":         str(row.get("單字設定", "") or ""),
    }

# ==============================================================================
# 動態資料讀取（Supabase）- 移除快取，每次 rerun 直接讀最新
# ==============================================================================
@_shared_cache(ttl=30)
def load_assignments():
    """只載入 assignments，ttl=30 秒"""
    try:
        sb  = get_supabase()
        res = sb.table("assignments").select("*").execute()
        if res.data:
            df = pd.DataFrame(res.data)
            df = _to_cn(df, ASSIGN_COLS)
            df = df.drop(columns=["id"], errors="ignore")
            return df
        return pd.DataFrame()
    except Exception as e:
        st.session_state['_load_error'] = str(e)
        return pd.DataFrame()

@_shared_cache(ttl=60)
def _load_logs_cached():
    """logs 資料，60秒快取，只撈必要欄位"""
    try:
        sb       = get_supabase()
        all_logs = []
        page     = 0
        while True:
            res = sb.table("logs").select(
                "created_at,name,group_id,question_id,result,student_answer,score,task_name"
            ).order("created_at", desc=False) \
             .range(page * 1000, (page + 1) * 1000 - 1) \
             .execute()
            if not res.data:
                break
            all_logs.extend(res.data)
            if len(res.data) < 1000:
                break
            page += 1
        if all_logs:
            df_l = pd.DataFrame(all_logs)
            df_l = _to_cn(df_l, LOGS_COLS)
            return df_l
        return pd.DataFrame()
    except:
        return pd.DataFrame()

@_shared_cache(ttl=30, max_entries=20)
def _load_logs_for_qids(qids_key: str, task_id: str = ""):
    """V2.9.611：只讀這些題目（和這個任務編號）的作答紀錄，取代下載全班全部紀錄；失敗回傳 None"""
    try:
        sb    = get_supabase()
        cols  = "created_at,name,group_id,question_id,result,student_answer,score,task_name"
        qids  = [q for q in qids_key.split(",") if q]
        rows  = []
        def _pull(make_q):
            page = 0
            while True:
                res = make_q().order("created_at", desc=False).range(page * 1000, (page + 1) * 1000 - 1).execute()
                if not res.data:
                    break
                rows.extend(res.data)
                if len(res.data) < 1000:
                    break
                page += 1
        for i in range(0, len(qids), 80):
            _chunk = qids[i:i + 80]
            _pull(lambda: sb.table("logs").select(cols).in_("question_id", _chunk))
        if task_id:
            _pull(lambda: sb.table("logs").select(cols).eq("task_name", task_id))
        if not rows:
            return pd.DataFrame()
        df = pd.DataFrame(rows)
        if task_id:
            df = df.drop_duplicates()
        return _to_cn(df, LOGS_COLS)
    except Exception:
        return None

# V2.9.609：每位學生只留最新一份紀錄（原本每答一題 ver+1 就另存一份整份紀錄，兩分鐘內可累積上百份）
@st.cache_resource
def _my_logs_store():
    import threading
    return {"lock": threading.Lock(), "d": {}}

def _load_my_logs_cached(stu_name: str, ver: int = 0):
    import time as _tm
    _s, _now = _my_logs_store(), _tm.time()
    with _s["lock"]:
        _e = _s["d"].get(stu_name)
        if _e is not None and _e[0] == ver and _now - _e[1] < 120:
            return _shallow(_e[2])
    _df = _fetch_my_logs(stu_name)
    with _s["lock"]:
        if _df is not None:
            _s["d"][stu_name] = (ver, _now, _df)
        for _k in [k for k, v in _s["d"].items() if _now - v[1] > 600]:  # 10 分鐘沒用就丟掉
            _s["d"].pop(_k, None)
    return _shallow(_df)

def _fetch_my_logs(stu_name: str):
    """V2.9.549：只撈單一學生的 logs（任務列表、複習用），不再下載全班全部紀錄"""
    try:
        sb   = get_supabase()
        rows = []
        page = 0
        while True:
            res = sb.table("logs").select(
                "created_at,name,group_id,question_id,result,student_answer,score,task_name"
            ).eq("name", stu_name).order("created_at", desc=False) \
             .range(page * 1000, (page + 1) * 1000 - 1) \
             .execute()
            if not res.data:
                break
            rows.extend(res.data)
            if len(res.data) < 1000:
                break
            page += 1
        if rows:
            return _to_cn(pd.DataFrame(rows), LOGS_COLS)
        return pd.DataFrame()
    except Exception:
        return None

def _load_my_logs(stu_name: str) -> pd.DataFrame:
    """這位學生自己的紀錄；寫入新紀錄後自動重新讀取。讀取失敗時退回舊方式（全部 logs 再篩選）"""
    df = _load_my_logs_cached(str(stu_name), st.session_state.get("_my_logs_ver", 0))
    if df is None:
        _all = _load_logs_cached()
        if _all.empty or '姓名' not in _all.columns:
            return pd.DataFrame()
        return _all[_all['姓名'] == stu_name].copy()
    return df

def _last_task_qid(stu_name, task_key) -> str:
    """V2.9.550：這位學生在這個任務最後作答的題目ID（接續上一次作答用）"""
    try:
        df = _load_my_logs(stu_name)
        if df is None or df.empty or '任務名稱' not in df.columns or '題目ID' not in df.columns:
            return ""
        d = df[df['任務名稱'].fillna('').astype(str) == str(task_key)]
        if '結果' in d.columns:
            d = d[~d['結果'].fillna('').astype(str).str.contains('📖', na=False)]
        if d.empty:
            return ""
        if '時間' in d.columns:
            d = d.sort_values('時間')
        return str(d.iloc[-1]['題目ID'])
    except Exception:
        return ""

def _last_task_attempt(stu_name, task_key):
    """V2.9.624：(最後作答題目ID, 那一次作答的 session_start)；接續上一次作答時用來還原同一個打亂順序"""
    try:
        res = get_supabase().table("logs").select("question_id,result,session_start") \
            .eq("name", stu_name).eq("task_name", str(task_key)) \
            .order("created_at", desc=True).limit(20).execute()
        for r in (res.data or []):
            if "📖" in str(r.get("result") or ""):
                continue
            return str(r.get("question_id") or ""), str(r.get("session_start") or "")
    except Exception:
        pass
    return "", ""

def _qord_ok(r) -> bool:
    """V2.9.624：這一題要不要參加打亂順序（只有單字、文法單選）
    V2.9.625：空白欄位可能是 NaN（合併不同題庫時產生），當成空白看"""
    def _sv(x):
        s = "" if x is None else str(x).strip()
        return "" if s.lower() in ("nan", "none", "nat") else s
    t = _sv(r.get("_type"))
    if t in ("vocab", "mcq"):
        return True
    if t in ("reading", "reading_mcq", "listen_phon", "listen_sent"):
        return False
    if "朗讀" in _sv(r.get("單元")):
        return False
    return (bool(_sv(r.get("單選答案")))
            or any(_sv(r.get(f"選項{o}")) for o in "ABCD")
            or "單選" in _sv(r.get("單元")))

def _qord_shuffle():
    """V2.9.624：單字、文法（單選）任務每次開始時把題目順序打亂。
    種子＝學生＋任務＋這次開始時間：重新開始就換一個順序；「接續上一次作答」用上一次的開始時間，
    排出和上一次一模一樣的順序，接續位置才會對。從第 N 題開始時，只打亂第 N 題以後的題目。"""
    import random as _rnd_o, re as _re_o
    _ss = st.session_state
    _ql = _ss.get("quiz_list")
    if not _ql:
        return
    _sig = (id(_ql), tuple(str(r.get("題目ID", "")) for r in _ql))
    if _ss.get("_qord_sig") == _sig:
        return
    _rs = str(_ss.pop("_resume_seed_start", "") or "")
    # 只在剛載入、還沒作答時打亂（更新程式當下正在作答的學生不會被打亂）
    if int(_ss.get("answered_count", 0) or 0) == 0 and all(_qord_ok(r) for r in _ql):
        _d = _re_o.sub(r"\D", "", _rs)
        if len(_d) >= 14:   # 接續作答記在上一次的同一次作答裡，下次接續還是同一個順序
            _ss["_ps_start"] = f"{_d[0:4]}-{_d[4:6]}-{_d[6:8]} {_d[8:10]}:{_d[10:12]}:{_d[12:14]}"
        _stamp = _re_o.sub(r"\D", "", _rs or str(_ss.get("_ps_start", "")))[:14]
        _seed = f"{_ss.get('user_name', '')}|{_ss.get('current_task_name', '')}|{_stamp}"
        _s0 = max(0, int(_ss.get("q_idx", 0) or 0))
        _tail = _ql[_s0:]
        _rnd_o.Random(_seed).shuffle(_tail)
        _ql[_s0:] = _tail
    _ss["_qord_sig"] = (id(_ql), tuple(str(r.get("題目ID", "")) for r in _ql))

def load_dynamic_data():
    """assignments + logs（相容舊版呼叫，不用快取）"""
    df_a = load_assignments()
    df_l = _load_logs_cached()
    return df_a, df_l
    try:
        sb       = get_supabase()
        all_logs = []
        page     = 0
        while True:
            res = sb.table("logs").select(
                "created_at,name,group_id,question_id,result,student_answer,score,task_name"
            ).order("created_at", desc=False) \
             .range(page * 1000, (page + 1) * 1000 - 1) \
             .execute()
            if not res.data:
                break
            all_logs.extend(res.data)
            if len(res.data) < 1000:
                break
            page += 1
        if all_logs:
            df_l = pd.DataFrame(all_logs)
            df_l = _to_cn(df_l, LOGS_COLS)
            return df_l
        return pd.DataFrame()
    except:
        return pd.DataFrame()

# ==============================================================================
# 動態資料寫入（Supabase）
# ==============================================================================
def append_to_sheet(worksheet_name: str, new_row: pd.DataFrame):
    """寫入一筆資料到 Supabase"""
    try:
        sb = get_supabase()
        row_dict = new_row.iloc[0].to_dict()

        if worksheet_name == "logs":
            en_row = _to_en_logs(row_dict)
            result = _insert_log(sb, en_row)
        elif worksheet_name == "assignments":
            en_row = _to_en_assign(row_dict)
            result = sb.table("assignments").insert(en_row).execute()
        else:
            return False

        return True
    except Exception as e:
        st.error(f"❌ Supabase 寫入失敗：{type(e).__name__}: {e}")
        return False


# ── V2.9.591：朗讀測驗「全部錄完一起評分」＋結束後列出結果 ─────────────────────
_RD_MODE_LBL = {"⚡ 快速答題": "🎤 每題評分", "⏩ 快速作答-接續上一次作答": "⏩ 每題評分-接續上次作答"}


def _rd_grade(score):
    if score is None:
        return "⚠️ 沒有評分"
    if score >= 90:
        return "✅ 優秀"
    if score >= 70:
        return "🟡 不錯"
    if score >= 50:
        return "🟠 需加強"
    return "❌ 請再試試"


def _rd_result_add(qi, text, heard, score):
    """記下這一題（同一題重錄就蓋掉舊的）→ 結束後列出結果"""
    res = st.session_state.get("rd_results") or {}
    res[int(qi)] = {"題號": int(qi) + 1, "評語": _rd_grade(score), "分數": score, "句子": text, "AI 聽到的內容": heard}
    st.session_state["rd_results"] = res


def _rd_score_audio(client, audio_bytes, read_text):
    """一段錄音 → (AI 聽到的內容, 分數)，和每題評分用同一套方法"""
    import io as _io
    tr = client.audio.transcriptions.create(model="whisper-1", file=("audio.wav", _io.BytesIO(audio_bytes), "audio/wav"), language="en")
    stt_text = tr.text.strip()
    read_clean = re.sub(r'[.,?!:;\'\"()\-]', '', read_text).strip()
    stt_clean = re.sub(r'[.,?!:;\'\"()\-]', '', stt_text).strip()
    if stt_clean and " ".join(stt_clean.lower().split()) == " ".join(read_clean.lower().split()):
        return stt_text, 100
    resp = client.chat.completions.create(
        model="gpt-4o-mini", max_tokens=10,
        messages=[{"role": "user", "content": (
            f"You are an English pronunciation evaluator for students.\n"
            f"Standard sentence: \"{read_clean}\"\n"
            f"Student said (transcribed): \"{stt_clean}\"\n"
            f"Ignore punctuation differences when comparing. "
            f"Score accuracy and completeness from 0 to 100. "
            f"Reply with ONLY a single integer, nothing else.")}])
    raw = resp.choices[0].message.content.strip()
    return stt_text, max(0, min(100, int(re.sub(r'[^0-9]', '', raw) or '0')))


def _rd_batch_record(q, read_text):
    """全部錄完一起評分：這一題只錄音、先存起來"""
    import time as _tm
    qi = st.session_state.q_idx
    store = st.session_state.get("rd_batch") or {}
    try:
        _ensure_practice_session()   # V2.9.592：記下這次的開始時間和練習方式（評分時才寫紀錄）
    except Exception:
        pass
    rec = st.audio_input("🎙️ 錄音", key=f"rdb_{qi}_{st.session_state.get(f'rd_rec_n_{qi}', 0)}")
    if rec is not None:
        try:
            b = rec.getvalue()
        except Exception:
            b = b""
        if b:
            old = store.get(qi) or {}
            store[qi] = {"audio": b, "text": read_text, "qid": q.get("題目ID", "N/A"),
                         "sec": old.get("sec") or round(_tm.time() - st.session_state.get(f"_q_start_time_{qi}", _tm.time()))}
            st.session_state["rd_batch"] = store
    if qi in store:
        st.success("✅ 這題錄好了，按「下一題」繼續（想重錄就再錄一次，會用最新的錄音）")
    else:
        st.caption("👇 按麥克風錄音；全部錄完後一起評分")
    st.caption(f"📼 已錄 {len(store)} 題")


def _rd_batch_score():
    """把存起來的錄音一次評分（同時送出），寫入紀錄，結果放進 rd_results"""
    store = st.session_state.get("rd_batch") or {}
    st.session_state["rd_batch"] = {}
    if not store:
        return
    from concurrent.futures import ThreadPoolExecutor
    import openai
    client = openai.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
    items = sorted(store.items())
    with st.spinner(f"🔄 {len(items)} 題一起評分中，請稍候..."):
        def _one(it):
            try:
                return _rd_score_audio(client, it[1]["audio"], it[1]["text"])
            except Exception as e:
                return (f"（評分失敗：{type(e).__name__}）", None)
        with ThreadPoolExecutor(max_workers=min(6, len(items))) as ex:
            outs = list(ex.map(_one, items))
        now = get_now().strftime("%Y-%m-%d %H:%M:%S")
        rows = []
        for (qi, it), (heard, score) in zip(items, outs):
            _rd_result_add(qi, it["text"], heard, score)
            if score is None:
                continue
            rows.append(_to_en_logs({"時間": now, "姓名": st.session_state.user_name, "分組": st.session_state.group_id,
                                     "題目ID": it["qid"], "結果": "練習" if st.session_state.get("practice_mode") else "🎤 朗讀",
                                     "學生答案": heard, "分數": score,
                                     "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": it["sec"]}))
            if st.session_state.get("_ps_start"):   # V2.9.592：回到主選單才評分 → 自己補上練習方式和開始時間
                rows[-1]["practice_mode"] = "📼 全部錄完一起評分"
                rows[-1]["session_start"] = str(st.session_state.get("_ps_start"))
        if rows:
            sb = get_supabase()
            try:
                if st.session_state.get("_log_extra_unsupported"):
                    raise RuntimeError("slim")
                sb.table("logs").insert(rows).execute()
                st.session_state["_my_logs_ver"] = st.session_state.get("_my_logs_ver", 0) + 1
            except Exception:
                for r in rows:
                    try:
                        _insert_log(sb, dict(r))
                    except Exception as e:
                        st.error(f"❌ 寫入失敗：{e}")


def _rd_render_summary():
    """朗讀結束：列出每一題的分數和 AI 聽到的內容"""
    sm = st.session_state.get("rd_summary") or {}
    rows = sm.get("rows") or []
    st.markdown(f"## 🎤 朗讀結果　{sm.get('mode', '')}")
    sc = [r["分數"] for r in rows if isinstance(r.get("分數"), (int, float))]
    c1, c2, c3 = st.columns(3)
    c1.metric("📝 完成題數", len(sc))
    c2.metric("📊 平均分數", round(sum(sc) / len(sc)) if sc else "—")
    c3.metric("✅ 90 分以上", sum(1 for x in sc if x >= 90))
    if rows:
        df = pd.DataFrame(rows)[["題號", "評語", "分數", "句子", "AI 聽到的內容"]]
        df["分數"] = df["分數"].apply(lambda x: "" if x is None else int(x))
        st.dataframe(df, hide_index=True, use_container_width=True,
                     column_config={"題號": st.column_config.NumberColumn("題號", width="small"),
                                    "分數": st.column_config.TextColumn("分數", width="small")})
        _low = [r for r in rows if isinstance(r.get("分數"), (int, float)) and r["分數"] < 70]
        if _low:
            st.caption("💡 70 分以下的題目：" + "、".join(f"第 {r['題號']} 題" for r in _low) + "，可以用練習模式再多唸幾次")
    if st.button("✅ 回任務列表", type="primary", use_container_width=True, key="rd_sum_close"):
        st.session_state["rd_summary"] = None
        st.rerun()
    show_version_caption()
    st.stop()

# ------------------------------------------------------------------------------
# 🔐 【權限控管與登入】
# ------------------------------------------------------------------------------
if not st.session_state.get('logged_in', False):
    # 登入頁只載入學生帳號（速度快）
    df_s = load_students_only()
    if df_s is None or df_s.empty:
        load_students_only.clear()
        df_s = load_students_only()
    st.title("✏️ 英文練習系統")  # V2.9.621：學生常和學習報告搞混
    st.caption("這裡是做題目的練習網站。要看作答紀錄，登入後點「📊 我的學習報告」。")
    st.caption("🔧 每天凌晨 3:00 系統維修（自動重新啟動約 1 分鐘），這段時間請不要作答或查看。")  # V2.9.632
    _, c, _ = st.columns([1, 1.2, 1])
    with c:
        if df_s is None or df_s.empty:
            st.error("⚠️ 帳號資料讀取失敗，請稍後重試。")
            if st.button("🔄 重新載入", type="primary", use_container_width=True, key="login_reload"):
                load_students_only.clear()
                st.rerun()
            st.stop()
        st.markdown("### 🔵 練習系統登入")
        # 作答裝置：V2.9.551 依瀏覽器的 User-Agent 自動判斷（手機→手機，筆電/桌機/平板→電腦/平板）；
        # 判斷不出來才沿用上次的選擇（記在網址 ?device=），預設電腦/平板。學生仍可手動改。
        _dev_opts = ["📱 手機", "💻 電腦/平板"]
        _dev_auto = None
        try:
            _ua = str(st.context.headers.get("User-Agent", "") or "")
            if _ua:
                _dev_auto = "phone" if re.search(r"iPhone|iPod|Windows Phone|Android.*Mobile|Mobi", _ua) else "pc"
        except Exception:
            _dev_auto = None
        _dev_pick = _dev_auto or st.query_params.get("device")
        _dev_default = 0 if _dev_pick == "phone" else 1
        with st.form("login_form"):
            # V2.9.541：關閉瀏覽器自動完成，不顯示之前登入過的帳號密碼
            i_id = st.text_input("帳號 (學號/員工編號)", key="l_id", autocomplete="off")
            i_pw = st.text_input("密碼", type="password", key="l_pw", autocomplete="new-password")
            i_dev = st.radio("作答裝置", _dev_opts, index=_dev_default, horizontal=True, key="l_device")
            if _dev_auto:
                st.caption("🔍 已自動偵測為「" + ("📱 手機" if _dev_auto == "phone" else "💻 電腦/平板") + "」，不對可以自己改")
            _login_submitted = st.form_submit_button("🚀 登入系統", use_container_width=True, type="primary")
        # Enter 鍵觸發登入
        st.markdown("""<script>
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Enter') {
                const btn = Array.from(document.querySelectorAll('button')).find(b => b.innerText.includes('登入系統'));
                if (btn) btn.click();
            }
        });
        </script>""", unsafe_allow_html=True)
        if _login_submitted:
            std_id, std_pw = standardize(i_id), standardize(i_pw)
            df_s['c_id'] = df_s['帳號'].apply(standardize)
            df_s['c_pw'] = df_s['密碼'].apply(standardize)
            user = df_s[df_s['c_id'] == std_id]
            if not user.empty and user.iloc[0]['c_pw'] == std_pw:
                _was_loaded = st.session_state.get('static_loaded', False)
                st.session_state.clear()
                st.session_state.update({
                    "logged_in": True,
                    "user_id": f"EA{std_id}",
                    "user_name": user.iloc[0]['姓名'],
                    "group_id": user.iloc[0]['分組'],
                    "view_mode": "管理後台" if is_admin(user.iloc[0]["分組"]) else "練習模式",
                    "static_loaded": _was_loaded,
                    "device_layout": "手機（1欄）" if "手機" in i_dev else "電腦/平板（2欄）",
                })
                st.query_params["device"] = "phone" if "手機" in i_dev else "pc"
                st.rerun()
            else:
                st.error("❌ 帳號或密碼錯誤")
        show_version_caption()
    st.stop()

# 載入靜態資料（有快取，重複登入幾乎瞬間）
if 'static_loaded' not in st.session_state:
    with st.spinner("⏳ 載入題庫中，請稍候..."):
        df_q, df_s, df_mcq = load_core_data()
        df_r, df_v, df_rm  = load_extended_data()
        df_lp, df_ls       = load_listening_data()
    st.session_state['static_loaded'] = True
else:
    df_q, df_s, df_mcq = load_core_data()
    df_r, df_v, df_rm  = load_extended_data()
    df_lp, df_ls       = load_listening_data()
df_a = load_assignments()
# df_l 延遲載入（不立即讀 logs）
df_l = pd.DataFrame()

# V2.9.540：按下開始後的第一次重跑就記下本次作答開始時間與練習方式
try:
    _ensure_practice_session()
except Exception:
    pass

def _get_df_l():
    """懶載入 logs，只在需要時才查詢"""
    _cached = _load_logs_cached()
    return _cached if not _cached.empty else pd.DataFrame()

if df_q is None or df_s is None:
    # 立即清快取重試一次
    load_core_data.clear(); load_extended_data.clear(); load_listening_data.clear()
    df_q, df_s, df_mcq = load_core_data()
df_r, df_v, df_rm = load_extended_data()
df_lp, df_ls = load_listening_data()

if df_q is None or df_s is None:
    st.error("⚠️ 題庫讀取失敗，請按下方按鈕重試。")
    st.caption("（通常是 Google Sheets API 暫時限流，幾秒後即可恢復）")
    err = st.session_state.get('_load_error', '')
    if err:
        with st.expander("🔍 錯誤詳情（給老師看）"):
            st.code(err)
    if st.button("🔄 重新載入", type="primary", use_container_width=True):
        load_core_data.clear(); load_extended_data.clear(); load_listening_data.clear()
        st.rerun()
    st.stop()

# ------------------------------------------------------------------------------
# 📦 【盒子 E：側邊排行】
# ------------------------------------------------------------------------------
with st.sidebar:
    st.write(f"👤 {st.session_state.user_name} ({st.session_state.group_id})")
    if is_admin(st.session_state.group_id):
        st.session_state.view_mode = st.radio("功能切換：", ["管理後台", "進入練習"], key="sidebar_view_mode")
    if st.button("🚪 登出系統", use_container_width=True, key="sidebar_logout"):
        st.session_state.clear()
        st.rerun()
    _my_report_button("sb")  # V2.9.620

    # 裝置類型（登入時選定，這裡可以再改；影響選項排列與版面）
    _device = st.selectbox(
        "📱 作答裝置",
        ["電腦/平板（2欄）", "手機（1欄）"],
        key="device_layout",
        help="登入時選的作答裝置，可在這裡更改"
    )
    st.session_state['mcq_cols'] = 1 if "手機" in _device else 2

    st.caption(f"Ver {VERSION}")
    if is_admin(st.session_state.get("group_id", "")):  # V2.9.607；V2.9.610：每 30 秒自動更新
        @st.fragment(run_every=30)
        def _mem_badge():
            st.caption(f"🧠 練習網站　記憶體 {_mem_mb()} MB｜在線 {_mem_sessions()} 人｜{get_now().strftime('%H:%M:%S')} 更新")
            _on, _anon = _online_names()  # V2.9.616
            _lst = "、".join(f"{n}×{c}" if c > 1 else n for n, c in sorted(_on.items()))
            st.caption(f"👥 在線 {len(_on)} 人：{_lst or '（無）'}" + (f"｜未登入 {_anon} 個分頁" if _anon else ""))
        _mem_badge()

_mem_log()  # V2.9.607：最多每 5 分鐘寫一行 [MEM] 到伺服器紀錄
try:  # V2.9.611
    _mem_watchdog()
    _mem_detail_watch()  # V2.9.612
    _mem_note_run()
except Exception:
    pass

# 作答版面：手機與電腦各一套
_is_phone = st.session_state.get('mcq_cols', 2) == 1
_in_quiz  = st.session_state.get('quiz_loaded', False)
if _is_phone:
    # 手機：縮小邊距與標題、放大文字與按鈕
    st.markdown("""<style>
    .block-container { padding-left:.6rem !important; padding-right:.6rem !important; padding-top:2.6rem !important; }
    .block-container h3 { font-size:1.15rem !important; line-height:1.4 !important; }
    .block-container [data-testid="stMarkdownContainer"] p,
    .block-container [data-testid="stMarkdownContainer"] li { font-size:1.15rem; line-height:1.55; }
    .block-container [data-testid="stCaptionContainer"] { font-size:.95rem; }
    div[data-testid="stButton"] button { min-height:2.9rem; }
    div[data-testid="stButton"] button p { font-size:1.15rem !important; }
    .block-container input[type="text"] { font-size:1.15rem !important; }
    .block-container .rm-passage { max-height:40vh; font-size:1.12rem; }
    </style>""", unsafe_allow_html=True)
    if _in_quiz:
        # 作答時並排的按鈕留在同一列（Streamlit 在窄螢幕預設會疊成一欄），減少上下捲動
        st.markdown("""<style>
        .block-container [data-testid="stHorizontalBlock"] { flex-wrap:nowrap !important; gap:.3rem !important; }
        .block-container [data-testid="stHorizontalBlock"] > div { min-width:0 !important; width:auto !important; flex:1 1 0 !important; }
        .block-container [data-testid="stHorizontalBlock"] div[data-testid="stButton"] button { padding-left:.1rem !important; padding-right:.1rem !important; }
        .block-container [data-testid="stVerticalBlock"] { gap:.5rem !important; }
        /* V2.9.548：單選／閱讀選項在手機上也自動換行、完整顯示 */
        .block-container .st-key-mc_area [data-testid="stHorizontalBlock"] div[data-testid="stButton"] button,
        .block-container .st-key-rm_area [data-testid="stHorizontalBlock"] div[data-testid="stButton"] button {
            height:auto !important; min-height:2.9rem; padding:.5rem .7rem !important; justify-content:flex-start !important; }
        .block-container .st-key-mc_area div[data-testid="stButton"] button *,
        .block-container .st-key-rm_area div[data-testid="stButton"] button * {
            white-space:normal !important; overflow:visible !important; text-overflow:clip !important;
            overflow-wrap:anywhere !important; word-break:break-word; text-align:left !important; max-width:100% !important; }
        </style>""", unsafe_allow_html=True)
elif _in_quiz:
    # 電腦作答：限制內容寬度、稍微放大文字，按鈕不會被拉得太長
    st.markdown("""<style>
    .block-container { max-width:1100px !important; }
    .block-container [data-testid="stMarkdownContainer"] p { font-size:1.08rem; }
    div[data-testid="stButton"] button p { font-size:1.08rem !important; }
    </style>""", unsafe_allow_html=True)

# 共用：產生含學生名字的班級標籤
def _group_label(g):
    stus = sorted(df_s[df_s['分組'] == g]['姓名'].tolist())
    return f"{g}（{'、'.join(stus)}）"

# 共用：產生列印用 HTML
def _gen_print_html(questions, mode, title="題目列表", group_logs=None, target_students=None):
    """
    mode:
      1 = 只列印題目
      2 = 題目 + 正確答案 + 解析
      3 = 題目 + 答案 + 解析 + 學生答題紀錄
    """
    rows_html = ""
    for i, q in enumerate(questions, 1):
        q_unit  = str(q.get('單元', ''))
        if '單選' in q_unit:
            q_text = str(q.get('單選題目') or q.get('中文題目') or '').strip()
            q_ans  = str(q.get('單選答案') or '').strip()
        elif '單字' in q_unit or q.get('_type') == 'vocab':
            q_text = str(q.get('中文意思') or '').strip()
            q_ans  = str(q.get('英文單字') or '').strip()
        elif q.get('_type') == 'reading' or '朗讀' in q_unit:
            q_text = str(q.get('朗讀句子') or '').strip()
            q_ans  = q_text
        else:
            q_text = str(q.get('重組中文題目') or q.get('中文題目') or '').strip()
            q_ans  = str(q.get('重組英文答案') or q.get('英文答案') or '').strip()
        q_analysis = str(q.get('解析') or q.get('單選解析') or '').strip()
        qid = str(q.get('題目ID', ''))

        ans_block     = ""
        analysis_block = ""
        record_block  = ""

        if mode >= 2:
            ans_block = f"<div class='ans'>✅ {q_ans}</div>"
            if q_analysis:
                analysis_block = f"<div class='note'>📝 {q_analysis}</div>"

        if mode >= 3 and group_logs is not None and target_students:
            stu_records = []
            for stu in target_students:
                stu_rows = group_logs[
                    (group_logs['姓名'] == stu) &
                    (group_logs['題目ID'] == qid) &
                    (~group_logs['結果'].str.contains('📖', na=False))
                ] if not group_logs.empty else pd.DataFrame()
                if stu_rows.empty:
                    stu_records.append(f"<span class='stu'>{stu}：未作答</span>")
                else:
                    hist = "".join(stu_rows.sort_values('時間')['結果'].tolist())
                    stu_records.append(f"<span class='stu'>{stu}：{hist}</span>")
            record_block = "<div class='records'>" + "　".join(stu_records) + "</div>"

        rows_html += f"""
        <div class='qblock'>
          <div class='qnum'>{i}.</div>
          <div class='qbody'>
            <div class='qtxt'>{q_text}</div>
            {ans_block}{analysis_block}{record_block}
          </div>
        </div>"""

    html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'>
    <title>{title}</title>
    <style>
      body {{ font-family: 'Microsoft JhengHei', Arial, sans-serif; font-size:13px; margin:20px; color:#222; }}
      h2 {{ font-size:16px; border-bottom:2px solid #333; padding-bottom:6px; }}
      .qblock {{ display:flex; margin-bottom:14px; page-break-inside:avoid; }}
      .qnum {{ min-width:30px; font-weight:bold; color:#555; }}
      .qbody {{ flex:1; }}
      .qtxt {{ margin-bottom:4px; white-space:pre-wrap; line-height:1.6; }}
      .ans {{ color:#1a7a1a; font-size:12px; margin:2px 0; }}
      .note {{ color:#555; font-size:11px; margin:2px 0; }}
      .records {{ font-size:11px; color:#333; margin-top:4px; background:#f5f5f5; padding:4px 6px; border-radius:4px; }}
      .stu {{ margin-right:10px; }}
      @media print {{
        body {{ margin:10px; }}
        button {{ display:none; }}
      }}
    </style></head><body>
    <h2>{title}</h2>
    {rows_html}
    <script>window.onload = function(){{ window.print(); }}</script>
    </body></html>"""
    return html

def _gen_print_pdf(questions, mode, title="題目列表", group_logs=None, target_students=None):
    """產生 PDF bytes，支援中文，格式清晰"""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.cidfonts import UnicodeCIDFont
    from reportlab.lib import colors
    import io

    # 內建 CJK 字體
    # 鎖定使用 HeiseiMin-W3（明體，支援繁體中文）
    fn = 'Helvetica'
    for cjk in ['HeiseiMin-W3', 'HeiseiKakuGo-W5', 'STSong-Light']:
        try:
            pdfmetrics.registerFont(UnicodeCIDFont(cjk))
            fn = cjk
            break
        except:
            continue

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4,
                            leftMargin=20*mm, rightMargin=20*mm,
                            topMargin=20*mm, bottomMargin=20*mm)

    black = colors.black
    style_title = ParagraphStyle('title', fontName=fn, fontSize=15, leading=22,
                                 spaceAfter=6, textColor=black, fontWeight='bold')
    style_q     = ParagraphStyle('q',    fontName=fn, fontSize=14, leading=22,
                                 spaceAfter=0, textColor=black, leftIndent=0)
    style_sub   = ParagraphStyle('sub',  fontName=fn, fontSize=14, leading=20,
                                 spaceAfter=0, textColor=black, leftIndent=0)
    style_blank = ParagraphStyle('blank',fontName=fn, fontSize=10, leading=14,
                                 spaceAfter=0, textColor=black)

    def safe(t):
        return str(t).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

    story = []
    story.append(Paragraph(safe(title), style_title))
    story.append(HRFlowable(width="100%", thickness=1, color=black))
    story.append(Spacer(1, 4*mm))

    for i, q in enumerate(questions, 1):
        q_unit = str(q.get("單元", ""))
        if "單選" in q_unit:
            q_text = str(q.get("單選題目") or q.get("中文題目") or "")
            q_ans  = str(q.get("單選答案") or "").strip()
        elif "單字" in q_unit or q.get("_type") == "vocab":
            q_text = str(q.get("中文意思") or "")
            q_ans  = str(q.get("英文單字") or "").strip()
        elif q.get("_type") == "reading" or "朗讀" in q_unit:
            q_text = str(q.get("朗讀句子") or "")
            q_ans  = q_text.strip()
        else:
            q_text = str(q.get("重組中文題目") or q.get("中文題目") or "")
            q_ans  = str(q.get("重組英文答案") or q.get("英文答案") or "").strip()
        q_analysis = str(q.get("解析") or q.get("單選解析") or "").strip()
        qid = str(q.get("題目ID", ""))

        # 題目
        story.append(Paragraph(f"<b>{i}.</b>  {safe(q_text)}", style_q))

        if mode == 1:
            # 只有題目：底下留 2mm 空白
            story.append(Spacer(1, 2*mm))
        elif mode >= 2:
            # 答案
            story.append(Spacer(1, 2*mm))
            story.append(Paragraph(f"<b>答案：</b>{safe(q_ans)}", style_sub))
            if q_analysis:
                story.append(Paragraph(f"<b>解析：</b>{safe(q_analysis)}", style_sub))
            if mode >= 3 and group_logs is not None and target_students:
                recs = []
                for stu in target_students:
                    rows = group_logs[
                        (group_logs["姓名"] == stu) &
                        (group_logs["題目ID"] == qid) &
                        (~group_logs["結果"].str.contains("📖", na=False))
                    ] if not group_logs.empty else pd.DataFrame()
                    hist = "".join(rows.sort_values("時間")["結果"].tolist()) if not rows.empty else "未作答"
                    recs.append(f"{stu}：{hist}")
                story.append(Paragraph("　".join(recs), style_sub))
            story.append(Spacer(1, 4*mm))

    doc.build(story)
    buf.seek(0)
    return buf.read()


# ── Google Drive 聽力音檔資料夾 ───────────────────────────────────────────────
GDRIVE_AUDIO_FOLDER_ID = "1tp1vjB2kSg60OBrdAj2kPm5fPI1ls9EO"

@st.cache_resource
def get_gdrive_audio_service():
    """取得可讀取 Drive 資料夾的 service（drive.readonly scope）"""
    from google.oauth2.service_account import Credentials
    from googleapiclient.discovery import build
    creds_dict = {
        "type": "service_account",
        "project_id":                  st.secrets["connections"]["gsheets"]["project_id"],
        "private_key_id":              st.secrets["connections"]["gsheets"]["private_key_id"],
        "private_key":                 st.secrets["connections"]["gsheets"]["private_key"],
        "client_email":                st.secrets["connections"]["gsheets"]["client_email"],
        "client_id":                   st.secrets["connections"]["gsheets"]["client_id"],
        "auth_uri":                    "https://accounts.google.com/o/oauth2/auth",
        "token_uri":                   "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_x509_cert_url":        st.secrets["connections"]["gsheets"].get("client_x509_cert_url", "")
    }
    creds = Credentials.from_service_account_info(
        creds_dict,
        scopes=["https://www.googleapis.com/auth/drive.readonly"]
    )
    return build("drive", "v3", credentials=creds)

@st.cache_data(ttl=3600)
def load_audio_file_index():
    """讀取音檔資料夾，建立 {總編號: file_id} 對照表，快取 1 小時"""
    try:
        svc     = get_gdrive_audio_service()
        results = svc.files().list(
            q=f"'{GDRIVE_AUDIO_FOLDER_ID}' in parents and trashed=false",
            fields="files(id, name)",
            pageSize=500
        ).execute()
        files = results.get("files", [])
        # 檔名格式：01-p.mp3 → key = "01-p"
        index = {}
        for f in files:
            name_no_ext = f["name"].rsplit(".", 1)[0]  # 去副檔名
            index[name_no_ext.lower()] = f["id"]
        return index
    except Exception as e:
        return {}

def get_audio_url(file_id):
    """回傳可直接播放的 Drive 音檔 URL"""
    return f"https://drive.google.com/uc?export=download&id={file_id}"

def _drive_file_id(link):
    """從 Drive 分享連結取出檔案 ID；本身就是 ID 則直接回傳"""
    s = str(link or "").strip()
    m = re.search(r"(?:/d/|[?&]id=)([A-Za-z0-9_-]{20,})", s)
    if m:
        return m.group(1)
    return s if re.fullmatch(r"[A-Za-z0-9_-]{20,}", s) else ""

@st.cache_data(ttl=3600, max_entries=100)  # V2.9.607：加上限
def _load_drive_image(file_id):
    """下載閱讀題圖片（檔案需設為「知道連結的任何人都能檢視」），快取 1 小時"""
    try:
        _r = requests.get(get_audio_url(file_id), timeout=10)
        if _r.status_code == 200 and _r.headers.get("Content-Type", "").startswith("image/"):
            return _r.content
    except:
        pass
    return None

# 閱讀題圖片資料夾（Drive「0000-閱讀圖片」，需分享給服務帳號）
GDRIVE_READING_IMG_FOLDER_ID = "1m75ySBx_Q1li6Ke3MKg-qdL1_0a7J56g"

@st.cache_data(ttl=600)
def load_reading_image_index():
    """讀取閱讀圖片資料夾，建立 {檔名小寫: file_id} 對照表，快取 10 分鐘"""
    try:
        svc   = get_gdrive_audio_service()
        index = {}
        token = None
        while True:
            res = svc.files().list(
                q=f"'{GDRIVE_READING_IMG_FOLDER_ID}' in parents and trashed=false",
                fields="nextPageToken, files(id, name)",
                pageSize=1000, pageToken=token
            ).execute()
            for f in res.get("files", []):
                index[f["name"].strip().lower()] = f["id"]
            token = res.get("nextPageToken")
            if not token:
                break
        return index
    except Exception:
        return {}

@st.cache_data(ttl=3600, max_entries=100)  # V2.9.607：加上限
def _load_drive_image_by_id(file_id):
    """用服務帳號下載 Drive 圖片（檔案不必公開），快取 1 小時"""
    try:
        return get_gdrive_audio_service().files().get_media(fileId=file_id).execute()
    except Exception:
        return None

def _get_reading_image(value):
    """「圖片」欄 → 圖片 bytes 或網址；可填檔名、Drive 連結/ID、http 網址。讀不到回傳 None"""
    v = str(value or "").strip()
    if not v:
        return None
    if re.search(r"\.(png|jpe?g|gif|webp)$", v, re.I) and not v.startswith("http"):
        _fid = load_reading_image_index().get(v.lower())
        return _load_drive_image_by_id(_fid) if _fid else None
    _fid = _drive_file_id(v)
    if _fid:
        return _load_drive_image_by_id(_fid) or _load_drive_image(_fid)
    return v if v.startswith("http") else None

# 閱讀單句文章框樣式：固定高度可捲動、表格可左右滑、對話泡泡
RM_PASSAGE_CSS = """<style>
.rm-passage { font-size:1.08rem; line-height:1.6; padding:14px 16px; border-radius:8px;
    background:var(--color-background-secondary, rgba(128,128,128,.08));
    max-height:45vh; overflow:auto; margin-bottom:12px; }
.rm-passage p { margin:0 0 .6em; }
.rm-passage .rm-tbl { overflow-x:auto; }
.rm-passage table { border-collapse:collapse; font-size:.85rem; width:100%; max-width:520px; }
.rm-passage th, .rm-passage td { border:1px solid rgba(128,128,128,.45); padding:3px 5px; text-align:center; }
.rm-passage .rm-chat { display:flex; flex-direction:column; gap:6px; }
.rm-passage .rm-msg { max-width:82%; padding:5px 11px; border-radius:12px; border:1px solid rgba(128,128,128,.35); line-height:1.4; }
.rm-passage .rm-msg.l { align-self:flex-start; }
.rm-passage .rm-msg.r { align-self:flex-end; background:rgba(13,106,110,.12); }
.rm-passage .rm-who { display:block; font-size:.7rem; opacity:.7; }
</style>"""

def _rm_passage_html(passage):
    """「答案」欄有 HTML 區塊就照原樣顯示，否則把換行轉成 <br>"""
    p = str(passage or "").strip()
    if not re.search(r"<(table|div|p|ul|ol)\b", p, re.I):
        p = p.replace("\n", "<br>")
    return f"<div class='rm-passage'>{p}</div>"



# ── V2.9.584：任務展開後的「📋 題目列表」：勾選題目 → 產生完整題目／翻譯／解析頁 ─────────────
_TQ_CSS = """<style>
.tq-page { font-size:1rem; line-height:1.6; }
.tq-grp { margin:10px 0 4px; padding:10px 12px; border-radius:8px; border:1px dashed rgba(128,128,128,.5); }
.tq-item { margin:10px 0; padding:10px 12px; border-radius:8px; border:1px solid rgba(128,128,128,.35); break-inside:avoid; }
.tq-h { font-weight:700; margin-bottom:4px; }
.tq-tag { font-size:.8rem; font-weight:400; opacity:.7; margin-left:6px; }
.tq-cols { display:grid; grid-template-columns:1fr 1fr; gap:12px; }
@media (max-width:640px) { .tq-cols { grid-template-columns:1fr; } }
.tq-lbl { font-size:.8rem; opacity:.7; }
.tq-opt { padding:1px 0 1px 8px; }
.tq-ok { color:#30a46c; font-weight:600; }
.tq-ans { margin-top:6px; color:#30a46c; font-weight:600; }
.tq-ex { margin-top:6px; padding:6px 9px; border-radius:6px; background:rgba(128,128,128,.10); }
.tq-cur { border:2px solid #f59e0b; }
.tq-page table { border-collapse:collapse; font-size:.85rem; max-width:560px; }
.tq-page th, .tq-page td { border:1px solid rgba(128,128,128,.45); padding:3px 5px; text-align:center; }
.tq-page img { max-width:100%; }
</style>"""

_TQ_KEYS = ['版本', '年度', '冊編號', '單元', '課編號', '句編號']


def _tq_index():
    """題庫：題目ID → (題型, 那一列)。和出題時的題目ID產生方式相同"""
    sig = tuple(len(d) if isinstance(d, pd.DataFrame) else -1 for d in (df_q, df_mcq, df_r, df_v, df_rm, df_ls, df_lp))
    cached = st.session_state.get("_tq_index")
    if cached and cached[0] == sig:
        return cached[1]
    idx = {}

    def add(df, pfx, kind, fn=None):
        if not isinstance(df, pd.DataFrame) or df.empty:
            return
        if fn is None and not all(c in df.columns for c in _TQ_KEYS):
            return
        for rec in df.to_dict('records'):
            q = fn(rec) if fn else pfx + '_'.join(str(rec.get(c, '')) for c in _TQ_KEYS)
            idx[q] = (kind, rec)
    add(df_q, '', '重組')
    add(df_mcq, '', '單選')          # 同一個 ID 時單選優先（和下載 PDF 相同）
    add(df_r, 'R_', '朗讀')
    add(df_v, 'V_', '單字')
    add(df_rm, 'RM_', '閱讀')
    add(df_ls, 'LS_', '聽力重組')
    add(df_lp, '', '聽力音標', _get_lp_qid)
    st.session_state["_tq_index"] = (sig, idx)
    return idx


def _tq_find(idx, qid):
    q = str(qid).strip()
    if q in idx:
        return idx[q]
    if q.startswith('V_') and q[2:] in idx:
        return idx[q[2:]]
    return None


def _tq_fields(kind, r):
    """→ (題目, 正確答案, 選項[(字母,內容)], 中文翻譯, 解析)"""
    def g(*cs):
        for c in cs:
            v = str(r.get(c, '') or '').strip()
            if v and v != 'nan':
                return v
        return ''
    opts = []
    if kind == '單選':
        q, a = g('單選題目', '中文題目'), g('單選答案')
        zh, ex = g('中文翻譯', '單選中文翻譯', '翻譯'), g('解析', '單選解析')
    elif kind == '閱讀':
        q, a = g('題目'), g('正確選項列出').upper()
        opts = [(o, g(f'選項{o}')) for o in 'ABCD' if g(f'選項{o}')]
        zh, ex = g('翻譯', '中文翻譯'), g('解析')
    elif kind == '重組':
        q, a = g('重組中文題目', '中文題目'), g('重組英文答案', '英文答案')
        zh, ex = g('中文翻譯'), g('解析')
    elif kind == '朗讀':
        q = a = g('朗讀句子')
        zh, ex = g('中文翻譯', '中文'), g('解析')
    elif kind == '單字':
        q, a = g('英文單字'), g('中文意思')
        zh, ex = '', g('解析')
    elif kind == '聽力重組':
        q = a = g('聽力重組英文答案')
        zh, ex = g('聽力重組中文翻譯'), g('解析')
    else:
        q, a = g('單字', '英文單字'), g('KK符號')
        zh, ex = '', g('解析')
    return q, a, opts, zh, ex


def _tq_rows(qid_str):
    """任務的題目ID清單（照出題順序、去重複）→ 題目列表"""
    idx = _tq_index()
    out, seen = [], set()
    for q in str(qid_str or '').split(','):
        q = q.strip()
        if not q or q == 'nan' or q in seen:
            continue
        seen.add(q)
        hit = _tq_find(idx, q)
        if hit:
            kind, rec = hit
            rec = _tq_ov(kind, rec)   # V2.9.594：這次登入改過的內容
            text, ans, opts, zh, ex = _tq_fields(kind, rec)
            if opts:
                text = text + ' ' + ' '.join(f"({o}) {t}" for o, t in opts)
        else:
            kind, rec, text, ans = '（題庫找不到）', {}, q, ''
        out.append({'序號': len(out) + 1, '題型': kind, '題目': re.sub(r'<[^>]+>', '', text).replace('\n', ' '),
                    '正確答案': ans, '_qid': q, '_kind': kind, '_rec': rec})
    # V2.9.585：閱讀題的「文章」欄＝第幾篇＋文章開頭（同一個題組編號相同）
    if any(r['_kind'] == '閱讀' for r in out):
        g2p = {}
        if isinstance(df_rm, pd.DataFrame) and not df_rm.empty and '題組' in df_rm.columns and '答案' in df_rm.columns:
            for g_, p_ in zip(df_rm['題組'].astype(str).str.strip(), df_rm['答案'].astype(str).str.strip()):
                if g_ and p_ and p_ != 'nan' and g_ not in g2p:
                    g2p[g_] = p_
        nums = {}
        for r in out:
            if r['_kind'] != '閱讀':
                r['文章'] = ''
                continue
            g_ = str(r['_rec'].get('題組', '') or '').strip()
            p_ = g2p.get(g_) or str(r['_rec'].get('答案', '') or '').strip()
            k_ = g_ or p_[:200] or r['_qid']
            nums.setdefault(k_, len(nums) + 1)
            snip = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', p_)).strip()
            r['文章'] = f"第{nums[k_]}篇｜" + (snip[:28] + ('…' if len(snip) > 28 else '') if snip else '（沒有文章）')
    return out


def _tq_txt(s):
    import html as _h
    return _h.escape(str(s or '').strip()).replace('\n', '<br>')


def _tq_rich(s):
    """題庫裡本來就有的 HTML（文章表格、<u> 底線）保留，其他換行變 <br>"""
    s = str(s or '').strip()
    if not re.search(r"<(table|div|p|ul|ol)\b", s, re.I):
        s = s.replace('\n', '<br>')
    return s.replace('\r', '').replace('\n', ' ')


def _tq_img_html(v):
    try:
        b = _get_reading_image(v)
    except Exception:
        b = None
    if isinstance(b, (bytes, bytearray)):
        import base64 as _b64
        mt = 'image/png' if bytes(b[:4]) == b'\x89PNG' else 'image/jpeg'
        return f"<img src='data:{mt};base64,{_b64.b64encode(bytes(b)).decode()}'>"
    if isinstance(b, str) and b.startswith('http'):
        return f"<img src='{_tq_txt(b)}'>"
    return f"<div class='tq-lbl'>⚠️ 圖片讀取失敗：{_tq_txt(v)}</div>" if v else ''


def _tq_page_html(rows, title='', cur_qid=None):
    """勾選的題目 → 完整題目／中文翻譯／正確答案／解析（閱讀題組先列整篇文章和全文翻譯）"""
    parts = [f"<h3>{_tq_txt(title)}</h3>" if title else '']
    shown_grp = set()
    for r in rows:
        kind, rec = r['_kind'], r['_rec']
        if not rec:
            parts.append(f"<div class='tq-item'><div class='tq-h'>{r['序號']}. {_tq_txt(r['_qid'])}</div>題庫裡找不到這一題</div>")
            continue
        text, ans, opts, zh, ex = _tq_fields(kind, rec)
        grp = str(rec.get('題組', '') or '').strip() if kind == '閱讀' else ''
        if kind == '閱讀' and (grp or str(rec.get('答案', '') or '').strip()) and (grp or r['_qid']) not in shown_grp:
            shown_grp.add(grp or r['_qid'])
            sib = [_tq_ov('閱讀', x) for x in (df_rm.to_dict('records') if isinstance(df_rm, pd.DataFrame) and grp else [rec])
                   if not grp or str(x.get('題組', '') or '').strip() == grp]
            passage = next((str(x.get('答案', '') or '').strip() for x in sib if str(x.get('答案', '') or '').strip()), '')
            full_zh = next((str(x.get('全文翻譯', '') or '').strip() for x in sib if str(x.get('全文翻譯', '') or '').strip()), '')
            imgs = []
            for x in sib:
                v = str(x.get('圖片', '') or '').strip()
                if v and v not in imgs:
                    imgs.append(v)
            src = '・'.join(v for v in [str(rec.get('考卷年度', '') or '').strip(), str(rec.get('學校', '') or '').strip(),
                                        (str(rec.get('卷別', '')).strip() + '卷') if str(rec.get('卷別', '') or '').strip() else ''] if v)
            parts.append("<div class='tq-grp'><div class='tq-h'>📖 閱讀文章" + (f"<span class='tq-tag'>{_tq_txt(src)}</span>" if src else '')
                         + "</div><div class='tq-cols'><div>" + _tq_rich(passage) + ''.join(_tq_img_html(v) for v in imgs)
                         + "</div><div><div class='tq-lbl'>🈶 全文翻譯</div>" + (_tq_txt(full_zh) or '（沒有全文翻譯）') + "</div></div></div>")
        en = _tq_rich(text) if kind == '閱讀' else _tq_txt(text)
        if opts:
            en += ''.join(f"<div class='tq-opt{' tq-ok' if o == ans else ''}'>{'✅ ' if o == ans else ''}({o}) {_tq_rich(t)}</div>" for o, t in opts)
        parts.append(
            f"<div class='tq-item{' tq-cur' if cur_qid and r['_qid'] == cur_qid else ''}'><div class='tq-h'>"
            f"{'👉 ' if cur_qid and r['_qid'] == cur_qid else ''}{r['序號']}.<span class='tq-tag'>{_tq_txt(kind)}</span></div>"
            f"<div class='tq-cols'><div><div class='tq-lbl'>🇬🇧 題目</div>{en}"
            + (f"<div class='tq-ans'>✅ 正確答案：{_tq_txt(ans)}</div>" if ans and kind != '朗讀' else '')
            + f"</div><div><div class='tq-lbl'>🈶 中文翻譯</div>{_tq_txt(zh) or '（沒有中文翻譯）'}</div></div>"
            f"<div class='tq-ex'><b>📝 解析</b><br>{_tq_txt(ex) or '（沒有解析）'}</div></div>")
    return "<div class='tq-page'>" + ''.join(parts) + "</div>"


def _tq_units(rows):
    """V2.9.588 閱讀題同一篇（題組）算一組，其他每題一組 → [[列號, ...], ...]（照第一次出現的順序）"""
    units, pos = [], {}
    for i, r in enumerate(rows):
        g = str(r['_rec'].get('題組', '') or '').strip() if r['_kind'] == '閱讀' and r['_rec'] else ''
        if g and g in pos:
            units[pos[g]].append(i)
            continue
        if g:
            pos[g] = len(units)
        units.append([i])
    return units


# ── V2.9.594：老師在浮動視窗修改翻譯／答案／解析 → 寫回題庫試算表 ─────────────
_TQ_TAB = {'單選': '單選', '閱讀': '閱讀單句', '重組': '重組', '朗讀': '朗讀', '單字': '拼單字', '聽力重組': '聽力句子重組'}
_TQ_EDIT = {   # V2.9.595：加英文題目／選項
    '單選': [('英文題目（含選項）', ['單選題目', '中文題目']), ('中文翻譯', ['中文翻譯', '單選中文翻譯', '翻譯']),
             ('正確答案', ['單選答案']), ('解析', ['解析', '單選解析'])],
    '閱讀': [('英文題目', ['題目']), ('選項A', ['選項A']), ('選項B', ['選項B']), ('選項C', ['選項C']), ('選項D', ['選項D']),
             ('中文翻譯', ['翻譯', '中文翻譯']), ('正確選項', ['正確選項列出']), ('解析', ['解析'])],
    '重組': [('中文題目', ['重組中文題目', '中文題目']), ('英文句子（答案）', ['重組英文答案', '英文答案']),
             ('中文翻譯', ['中文翻譯']), ('解析', ['解析'])],
    '朗讀': [('英文句子', ['朗讀句子']), ('中文翻譯', ['中文翻譯', '中文']), ('解析', ['解析'])],
    '單字': [('英文單字', ['英文單字']), ('中文意思', ['中文意思']), ('解析', ['解析'])],
    '聽力重組': [('英文句子（答案）', ['聽力重組英文答案']), ('中文翻譯', ['聽力重組中文翻譯']), ('解析', ['解析'])],
}
_TQ_ANS_LBL = ('正確答案', '正確選項', '英文句子（答案）', '英文單字')   # 改了會影響對錯判斷
_TQ_LOG_TAB = '題庫修改紀錄'


def _tq_n(v):
    return re.sub(r'\.0$', '', str(v if v is not None else '').strip())


def _tq_okey(kind, rec):
    return (_TQ_TAB.get(kind, kind),) + tuple(_tq_n(rec.get(k, '')) for k in _TQ_KEYS)


def _tq_ov(kind, rec):
    """這次登入改過的內容（題庫快取 10 分鐘，先蓋上去讓老師馬上看到）"""
    if not rec:
        return rec
    ov = st.session_state.get('_tq_over', {}).get(_tq_okey(kind, rec))
    return {**rec, **ov} if ov else rec


def _tq_ov_set(kind, rec, ch):
    st.session_state.setdefault('_tq_over', {}).setdefault(_tq_okey(kind, rec), {}).update(ch)


def _tq_col(rec, cands):
    for c in cands:
        if _tq_n(rec.get(c, '')) not in ('', 'nan'):
            return c
    return next((c for c in cands if c in rec), None)


def _tq_book():
    import gspread
    from google.oauth2.service_account import Credentials
    gs = st.secrets["connections"]["gsheets"]
    info = {"type": "service_account", "project_id": gs["project_id"], "private_key_id": gs["private_key_id"],
            "private_key": gs["private_key"], "client_email": gs["client_email"], "client_id": gs["client_id"],
            "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token",
            "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
            "client_x509_cert_url": gs.get("client_x509_cert_url", "")}
    gc = gspread.authorize(Credentials.from_service_account_info(
        info, scopes=["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]))
    ref = str(gs["spreadsheet"])
    return gc.open_by_url(ref) if ref.startswith("http") else gc.open_by_key(ref)


def _tq_save(kind, rec, changes, qid):
    """用 版本／年度／冊編號／單元／課編號／句編號 找到那一列（要剛好一列）再寫入；回傳 (成功?, 訊息)"""
    import gspread
    tab = _TQ_TAB[kind]
    book = _tq_book()
    ws = book.worksheet(tab)
    vals = ws.get_all_values()
    if not vals:
        return False, f"「{tab}」分頁是空的"
    head = [str(h).strip() for h in vals[0]]
    miss = [k for k in _TQ_KEYS if k not in head]
    if miss:
        return False, f"「{tab}」分頁找不到欄位：{'、'.join(miss)}"
    ki = [head.index(k) for k in _TQ_KEYS]
    want = [_tq_n(rec.get(k, '')) for k in _TQ_KEYS]
    hits = [i for i, row in enumerate(vals[1:], start=2)
            if [_tq_n(row[j]) if j < len(row) else '' for j in ki] == want]
    if len(hits) != 1:
        return False, f"「{tab}」分頁裡符合 {qid} 的有 {len(hits)} 列（要剛好 1 列），沒有寫入"
    r = hits[0]
    old = vals[r - 1]
    data, logs = [], []
    now = get_now().strftime("%Y-%m-%d %H:%M:%S")
    who = str(st.session_state.get("user_name", "") or "")
    for col, new in changes.items():
        if col not in head:
            return False, f"「{tab}」分頁沒有「{col}」欄，沒有寫入"
        c = head.index(col) + 1
        data.append({'range': gspread.utils.rowcol_to_a1(r, c), 'values': [[new]]})
        logs.append([now, who, tab, qid, r, col, old[c - 1] if c - 1 < len(old) else '', new])
    ws.batch_update(data, value_input_option='RAW')
    try:   # 修改紀錄（失敗不影響已寫入的內容）
        try:
            lw = book.worksheet(_TQ_LOG_TAB)
        except Exception:
            lw = book.add_worksheet(title=_TQ_LOG_TAB, rows=200, cols=8)
            lw.append_row(['時間', '老師', '分頁', '題目ID', '列', '欄位', '原本', '改成'], value_input_option='RAW')
        lw.append_rows(logs, value_input_option='RAW')
    except Exception:
        pass
    return True, f"已寫入「{tab}」第 {r} 列（{'、'.join(changes)}）"


def _tq_rerun():
    try:
        st.rerun(scope="fragment")
    except Exception as e:
        if type(e).__name__ in ("StopException", "RerunException", "RerunData"):
            raise
        st.rerun()


def _tq_editor(r, key, ek):
    kind, rec = r['_kind'], r['_rec']
    flds = []
    for lbl, cands in _TQ_EDIT[kind]:
        c = _tq_col(rec, cands)
        if c:
            flds.append((lbl, c, rec))
    if kind == '閱讀' and '全文翻譯' in rec:
        grp = str(rec.get('題組', '') or '').strip()
        sib = [_tq_ov('閱讀', x) for x in df_rm.to_dict('records') if str(x.get('題組', '') or '').strip() == grp] \
            if grp and isinstance(df_rm, pd.DataFrame) and not df_rm.empty else []
        holder = next((x for x in sib if _tq_n(x.get('全文翻譯', '')) not in ('', 'nan')), rec)
        flds.append(('全文翻譯（整篇共用）', '全文翻譯', holder))
    if not flds:
        st.warning("這一題在題庫裡沒有可以修改的欄位。")
        return
    st.markdown(f"**✏️ 修改第 {r['序號']} 題**（{kind}｜{r['_qid']}）")
    fk = re.sub(r'\W', '_', f"{key}_{r['_qid']}")
    with st.form(f"tq_form_{fk}"):
        vals = []
        for i, (lbl, c, tr) in enumerate(flds):
            old = _tq_n(tr.get(c, ''))
            old = '' if old == 'nan' else str(tr.get(c, '') or '').strip()
            _wl = f"{lbl}（改了以後，之前的作答紀錄不會重算對錯）" if lbl in _TQ_ANS_LBL else lbl
            if lbl in ('正確答案', '正確選項', '英文單字') or lbl.startswith('選項'):
                vals.append(st.text_input(_wl, value=old, key=f"tq_f_{fk}_{i}"))
            elif lbl in _TQ_ANS_LBL:
                vals.append(st.text_area(_wl, value=old, height=70, key=f"tq_f_{fk}_{i}"))
            else:
                vals.append(st.text_area(lbl, value=old, height=140 if '全文' in lbl else 90, key=f"tq_f_{fk}_{i}"))
        b1, b2 = st.columns(2)
        save = b1.form_submit_button("💾 儲存到題庫", type="primary", use_container_width=True)
        cancel = b2.form_submit_button("取消", use_container_width=True)
    if cancel:
        st.session_state.pop(ek, None)
        _tq_rerun()
    if save:
        groups = {}
        for (lbl, c, tr), v in zip(flds, vals):
            v = str(v or '').strip()
            if lbl == '正確選項':
                v = v.upper()
            old = str(tr.get(c, '') or '').strip()
            if v != ('' if old == 'nan' else old):
                groups.setdefault(id(tr), (tr, {}))[1][c] = v
        if not groups:
            st.session_state[f"tq_msg_{key}"] = (True, "沒有改動")
            st.session_state.pop(ek, None)
        else:
            msgs, all_ok = [], True
            with st.spinner("寫入題庫中…"):
                for tr, ch in groups.values():
                    try:
                        ok, m = _tq_save(kind, tr, ch, r['_qid'])
                    except Exception as e:
                        ok, m = False, f"寫入失敗：{type(e).__name__}: {e}"
                    if ok:
                        _tq_ov_set(kind, tr, ch)
                    msgs.append(m)
                    all_ok = all_ok and ok
            st.session_state[f"tq_msg_{key}"] = (all_ok, "；".join(msgs)
                                                 + ("。其他老師和學生約 10 分鐘內會看到新內容。" if all_ok else ""))
            if all_ok:
                st.session_state.pop(ek, None)
        _tq_rerun()


def _tq_dialog_body(rows, key):
    """浮動視窗：一次看一組（閱讀題同一篇的題目一起列，👉 標出點的那一題），上一／下一一次跳一組"""
    ck = f"tq_cur_{key}"
    rows = [dict(r, _rec=_tq_ov(r['_kind'], r['_rec'])) for r in rows]   # V2.9.594：改過的內容馬上顯示
    _msg = st.session_state.pop(f"tq_msg_{key}", None)
    if _msg:
        (st.success if _msg[0] else st.error)(("✅ " if _msg[0] else "❌ ") + _msg[1])
    i = max(0, min(int(st.session_state.get(ck, 0)), len(rows) - 1))
    units = _tq_units(rows)
    u = next((k for k, un in enumerate(units) if i in un), 0)
    unit = units[u]
    multi = len(unit) > 1
    c1, c2, c3 = st.columns([1, 2, 1])
    c1.button("◀ 上一篇" if multi else "◀ 上一題", key=f"tq_prev_{key}", disabled=u == 0, use_container_width=True,
              on_click=lambda: st.session_state.update({ck: units[max(u - 1, 0)][0]}))
    nums = [rows[k]['序號'] for k in unit]
    lbl = (f"第 {nums[0]}–{nums[-1]} 題" if nums == list(range(nums[0], nums[-1] + 1)) else "第 " + "、".join(map(str, nums)) + " 題") \
        if multi else f"第 {nums[0]} 題"
    c2.markdown(f"<div style='text-align:center;padding-top:.4rem'>{lbl}（共 {len(rows)} 題）</div>", unsafe_allow_html=True)
    c3.button("下一篇 ▶" if multi else "下一題 ▶", key=f"tq_next_{key}", disabled=u >= len(units) - 1,
              use_container_width=True, on_click=lambda: st.session_state.update({ck: units[min(u + 1, len(units) - 1)][0]}))
    st.markdown(_TQ_CSS + _tq_page_html([rows[k] for k in unit], cur_qid=rows[i]['_qid'] if multi else None)
                .replace('$', '&#36;'), unsafe_allow_html=True)
    # V2.9.594：✏️ 修改（寫回題庫試算表）
    ek = f"tq_edit_{key}"
    ed_rows = [rows[k] for k in unit if rows[k]['_kind'] in _TQ_EDIT and rows[k]['_rec']]
    cur_ed = next((x for x in ed_rows if x['_qid'] == st.session_state.get(ek)), None)
    if cur_ed is not None:
        st.divider()
        _tq_editor(cur_ed, key, ek)
    elif ed_rows:
        bc = st.columns(min(len(ed_rows), 5))
        for j, x in enumerate(ed_rows):
            bc[j % 5].button(f"✏️ 修改第 {x['序號']} 題", key=f"tq_eb_{key}_{x['_qid']}", use_container_width=True,
                             on_click=lambda q=x['_qid']: st.session_state.update({ek: q}))


def _tq_open(rows, key):
    try:
        @st.dialog("📖 題目・中文翻譯・解析", width="large")
        def _dlg():
            _tq_dialog_body(rows, key)
        _dlg()
    except Exception as e:
        if type(e).__name__ in ("StopException", "RerunException", "RerunData"):
            raise
        with st.container(border=True):   # 舊版 Streamlit 沒有浮動視窗時，放在表格下面
            _tq_dialog_body(rows, key)


@st.fragment
def _tq_frag(qid_str, key, title=''):
    """V2.9.587 題目列表自己重跑：點一題只重畫這一塊，不會整個導師中心變灰重跑"""
    _tq_render(qid_str, key, title)


def _tq_render(qid_str, key, title=''):
    rows = _tq_rows(qid_str)
    if not rows:
        return
    st.divider()
    st.markdown(f"**📋 題目列表**（共 {len(rows)} 題）")
    st.caption("👆 點表格最左邊的方框選一題，會跳出浮動視窗看題目、中文翻譯和解析（視窗裡可以按上一題／下一題）；"
               "選另一題會自動換過去")
    _has_art = any(r.get('文章') for r in rows)
    view = pd.DataFrame(rows)[['序號', '題型'] + (['文章'] if _has_art else []) + ['題目', '正確答案']]
    cfg = {"序號": st.column_config.NumberColumn("序號", width=50), "題型": st.column_config.TextColumn("題型", width=60),
           "文章": st.column_config.TextColumn("文章（同一篇＝同一個題組）", width=230),
           "題目": st.column_config.TextColumn("題目", width="large"), "正確答案": st.column_config.TextColumn("正確答案", width=110)}
    try:
        ev = st.dataframe(view, use_container_width=True, hide_index=True, column_config=cfg,
                          on_select="rerun", selection_mode="single-row", key=f"tq_tbl_{key}")
        sel = [int(i) for i in ev.selection.rows]
    except TypeError:
        st.dataframe(view, use_container_width=True, hide_index=True, column_config=cfg)
        sel = []
    # V2.9.586 單選：選另一題會直接取代原本的；只有「選的題目換了」才跳出視窗（其他按鈕重跑時不會一直跳）
    cur = sel[0] if sel and 0 <= sel[0] < len(rows) else None
    if cur != st.session_state.get(f"tq_last_{key}"):
        st.session_state[f"tq_last_{key}"] = cur
        if cur is not None:
            st.session_state[f"tq_cur_{key}"] = cur
            _tq_open(rows, key)

    # 全部題目的翻譯解析檔（要列印時才產生，避免每次都把圖片打包）
    if st.button(f"📄 產生全部 {len(rows)} 題的翻譯解析檔（可列印）", key=f"tq_mk_{key}"):
        st.session_state[f"tq_doc_{key}"] = True
    if st.session_state.get(f"tq_doc_{key}"):
        doc = ("<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
               f"<title>{_tq_txt(title or '翻譯解析')}</title>" + _TQ_CSS.replace('<style>', '<style>body{font-family:sans-serif;max-width:1000px;margin:20px auto;padding:0 16px;}')
               + "</head><body>" + _tq_page_html(rows, title=f"{title}｜翻譯解析（{len(rows)} 題）") + "</body></html>")
        fname = re.sub(r'[\\/:*?<>|]', '_', title or '翻譯解析')[:80] + '-翻譯解析.html'   # f-string 裡不能放反斜線（舊版 Python）
        st.download_button("⬇️ 下載翻譯解析檔（HTML，用瀏覽器開啟可列印）", data=doc.encode('utf-8'),
                           file_name=fname, mime="text/html", key=f"tq_dl_{key}")



@st.cache_resource
def get_gdrive_service():
    from google.oauth2.service_account import Credentials
    from googleapiclient.discovery import build
    creds_dict = {
        "type": "service_account",
        "project_id":                  st.secrets["connections"]["gsheets"]["project_id"],
        "private_key_id":              st.secrets["connections"]["gsheets"]["private_key_id"],
        "private_key":                 st.secrets["connections"]["gsheets"]["private_key"],
        "client_email":                st.secrets["connections"]["gsheets"]["client_email"],
        "client_id":                   st.secrets["connections"]["gsheets"]["client_id"],
        "auth_uri":                    "https://accounts.google.com/o/oauth2/auth",
        "token_uri":                   "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_x509_cert_url":        st.secrets["connections"]["gsheets"].get("client_x509_cert_url", "")
    }
    creds = Credentials.from_service_account_info(creds_dict,
              scopes=["https://www.googleapis.com/auth/drive.file"])
    return build("drive", "v3", credentials=creds)

def _upload_pdf_to_gdrive(pdf_bytes, filename):
    """上傳 PDF 到 Google Drive，回傳分享連結"""
    from googleapiclient.http import MediaIoBaseUpload
    import io
    svc   = get_gdrive_service()
    meta  = {"name": filename, "parents": [GDRIVE_FOLDER_ID]}
    media = MediaIoBaseUpload(io.BytesIO(pdf_bytes), mimetype="application/pdf")
    f     = svc.files().create(
                body=meta, media_body=media, fields="id,webViewLink",
                supportsAllDrives=True
            ).execute()
    svc.permissions().create(
        fileId=f["id"],
        body={"type":"anyone","role":"reader"},
        supportsAllDrives=True
    ).execute()
    return f["webViewLink"]

def _upload_gdocs_to_gdrive(text_content, filename):
    """上傳純文字並轉成 Google Docs，回傳分享連結"""
    from googleapiclient.http import MediaIoBaseUpload
    import io
    svc   = get_gdrive_service()
    # 直接上傳為 Google Docs 格式
    meta  = {
        "name": filename,
        "mimeType": "application/vnd.google-apps.document",
        "parents": [GDRIVE_FOLDER_ID]
    }
    media = MediaIoBaseUpload(io.BytesIO(text_content.encode('utf-8')), mimetype="text/plain")
    doc   = svc.files().create(
                body=meta, media_body=media, fields="id,webViewLink",
                supportsAllDrives=True
            ).execute()
    svc.permissions().create(
        fileId=doc["id"],
        body={"type":"anyone","role":"writer"},
        supportsAllDrives=True
    ).execute()
    return doc["webViewLink"]

def _create_question_sheet(questions, mode, title="題目列表", group_logs=None, target_students=None):
    """建立 Google Sheets 題目表，回傳試算表連結"""
    import gspread
    from google.oauth2.service_account import Credentials

    creds_dict = {
        "type": "service_account",
        "project_id":                  st.secrets["connections"]["gsheets"]["project_id"],
        "private_key_id":              st.secrets["connections"]["gsheets"]["private_key_id"],
        "private_key":                 st.secrets["connections"]["gsheets"]["private_key"],
        "client_email":                st.secrets["connections"]["gsheets"]["client_email"],
        "client_id":                   st.secrets["connections"]["gsheets"]["client_id"],
        "auth_uri":                    "https://accounts.google.com/o/oauth2/auth",
        "token_uri":                   "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_x509_cert_url":        st.secrets["connections"]["gsheets"].get("client_x509_cert_url","")
    }
    scopes = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]
    creds  = Credentials.from_service_account_info(creds_dict, scopes=scopes)
    gc     = gspread.authorize(creds)

    # 在指定資料夾建立試算表
    sh = gc.create(title, folder_id=GDRIVE_FOLDER_ID)
    ws = sh.sheet1

    # 建立標題列
    headers = ["#", "題目"]
    if mode >= 2:
        headers += ["答案", "解析"]
    if mode >= 3 and target_students:
        headers += target_students

    ws.append_row(headers)

    # 寫入題目
    for i, q in enumerate(questions, 1):
        q_unit = str(q.get('單元', ''))
        if '單選' in q_unit:
            q_text = str(q.get('單選題目') or q.get('中文題目') or '').strip()
            q_ans  = str(q.get('單選答案') or '').strip()
        elif '單字' in q_unit or q.get('_type') == 'vocab':
            q_text = str(q.get('中文意思') or '').strip()
            q_ans  = str(q.get('英文單字') or '').strip()
        elif q.get('_type') == 'reading' or '朗讀' in q_unit:
            q_text = str(q.get('朗讀句子') or '').strip()
            q_ans  = q_text
        else:
            q_text = str(q.get('重組中文題目') or q.get('中文題目') or '').strip()
            q_ans  = str(q.get('重組英文答案') or q.get('英文答案') or '').strip()
        q_analysis = str(q.get('解析') or q.get('單選解析') or '').strip()
        qid = str(q.get('題目ID', ''))

        row = [i, q_text]
        if mode >= 2:
            row += [q_ans, q_analysis]
        if mode >= 3 and group_logs is not None and target_students:
            for stu in target_students:
                rows = group_logs[
                    (group_logs['姓名'] == stu) & (group_logs['題目ID'] == qid) &
                    (~group_logs['結果'].str.contains('📖', na=False))
                ] if not group_logs.empty else pd.DataFrame()
                hist = "".join(rows.sort_values('時間')['結果'].tolist()) if not rows.empty else "未作答"
                row.append(hist)
        ws.append_row(row)

    # 格式化標題列（粗體）
    ws.format('A1:Z1', {'textFormat': {'bold': True}, 'backgroundColor': {'red': 0.9, 'green': 0.9, 'blue': 0.9}})
    # 設定任何人可以閱覽
    sh.share(None, perm_type='anyone', role='reader')

    return sh.url

def _gen_plain_text(questions, mode, title="題目列表", group_logs=None, target_students=None):
    """產生純文字（供 Google Docs 用）"""
    lines = [title, "=" * 50, ""]
    for i, q in enumerate(questions, 1):
        q_unit = str(q.get('單元', ''))
        if '單選' in q_unit:
            q_text = str(q.get('單選題目') or q.get('中文題目') or '').strip()
            q_ans  = str(q.get('單選答案') or '').strip()
        elif '單字' in q_unit or q.get('_type') == 'vocab':
            q_text = str(q.get('中文意思') or '').strip()
            q_ans  = str(q.get('英文單字') or '').strip()
        elif q.get('_type') == 'reading' or '朗讀' in q_unit:
            q_text = str(q.get('朗讀句子') or '').strip()
            q_ans  = q_text
        else:
            q_text = str(q.get('重組中文題目') or q.get('中文題目') or '').strip()
            q_ans  = str(q.get('重組英文答案') or q.get('英文答案') or '').strip()
        q_analysis = str(q.get('解析') or q.get('單選解析') or '').strip()
        qid = str(q.get('題目ID', ''))
        lines.append(f"{i}. {q_text}")
        if mode >= 2:
            lines.append(f"   答案：{q_ans}")
            if q_analysis:
                lines.append(f"   解析：{q_analysis}")
        if mode >= 3 and group_logs is not None and target_students:
            for stu in target_students:
                rows = group_logs[
                    (group_logs['姓名'] == stu) & (group_logs['題目ID'] == qid) &
                    (~group_logs['結果'].str.contains('📖', na=False))
                ] if not group_logs.empty else pd.DataFrame()
                hist = "".join(rows.sort_values('時間')['結果'].tolist()) if not rows.empty else "未作答"
                lines.append(f"   {stu}：{hist}")
        lines.append("")
    return "\n".join(lines)

def _gen_csv(questions, mode, group_logs=None, target_students=None):
    """產生 CSV，每題一行，可直接貼入 Google Sheets"""
    import csv, io
    output = io.StringIO()
    headers = ["#", "題目"]
    if mode >= 2:
        headers += ["答案", "解析"]
    if mode >= 3 and target_students:
        headers += target_students
    writer = csv.writer(output)
    writer.writerow(headers)
    for i, q in enumerate(questions, 1):
        q_unit = str(q.get("單元", ""))
        if "單選" in q_unit:
            q_text = str(q.get("單選題目") or q.get("中文題目") or "").strip()
            q_ans  = str(q.get("單選答案") or "").strip()
        elif "單字" in q_unit or q.get("_type") == "vocab":
            q_text = str(q.get("中文意思") or "").strip()
            q_ans  = str(q.get("英文單字") or "").strip()
        elif q.get("_type") == "reading" or "朗讀" in q_unit:
            q_text = str(q.get("朗讀句子") or "").strip()
            q_ans  = q_text
        else:
            q_text = str(q.get("重組中文題目") or q.get("中文題目") or "").strip()
            q_ans  = str(q.get("重組英文答案") or q.get("英文答案") or "").strip()
        q_analysis = str(q.get("解析") or q.get("單選解析") or "").strip()
        qid = str(q.get("題目ID", ""))
        row = [i, q_text]
        if mode >= 2:
            row += [q_ans, q_analysis]
        if mode >= 3 and group_logs is not None and target_students:
            for stu in target_students:
                rows = group_logs[
                    (group_logs["姓名"] == stu) & (group_logs["題目ID"] == qid) &
                    (~group_logs["結果"].str.contains("📖", na=False))
                ] if not group_logs.empty else pd.DataFrame()
                hist = "".join(rows.sort_values("時間")["結果"].tolist()) if not rows.empty else "未作答"
                row.append(hist)
        writer.writerow(row)
    return ("\ufeff" + output.getvalue()).encode("utf-8")

if is_admin(st.session_state.group_id) and st.session_state.view_mode == "管理後台":
    hc1, hc2, hc3 = st.columns([3, 1, 1])
    hc1.markdown("## 🟢 導師中心")
    if hc2.button("🔄 更新資料", use_container_width=True, key="admin_refresh"):
        load_core_data.clear(); load_extended_data.clear(); load_listening_data.clear()
        st.cache_data.clear()
        st.rerun()
    if hc3.button("🧪 測試寫入", use_container_width=True, key="test_write"):
        try:
            sb_t = get_supabase()
            test_row = {
                "created_at": get_now().strftime("%Y-%m-%d %H:%M:%S"),
                "name": "測試",
                "group_id": "TEST",
                "question_id": "TEST_001",
                "result": "🧪",
                "student_answer": "",
                "score": ""
            }
            res = _insert_log(sb_t, test_row)
            st.success(f"✅ Supabase 寫入成功！")
        except Exception as e:
            st.error(f"❌ 寫入失敗：{e}")

    t1, t2, t3, t4, t5 = st.tabs(["📋 指派任務", "📋 學生名單", "📖 題目講解", "🏆 競賽結果", "🗣️ 對話練習"])

    with t1:
        # 指派任務獨立更新鍵（只更新 assignments）
        _t1_col1, _t1_col2 = st.columns([5, 1])
        _t1_col1.caption(f"任務資料：{len(df_a)} 筆")
        if _t1_col2.button("🔄", key="t1_refresh", help="更新任務資料"):
            load_assignments.clear()
            st.session_state['_a2_cache_stale'] = True
            st.rerun()
        # 重新取得最新 df_a（可能剛更新）
        df_a = load_assignments()
        # 發布成功後清空表單（在 widget 渲染前執行）
        if st.session_state.pop('t1_clear_form', False):
            for k in [
                # 題型 checkbox
                't1_inc_q', 't1_inc_mcq', 't1_inc_reading', 't1_inc_vocab', 't1_inc_rm',
                # 重組題篩選
                't1_v', 't1_u', 't1_y', 't1_b', 't1_l', 't1_start_sent', 't1_q_count',
                't1_grammar', 't1_diff',
                # 單選題篩選
                'mc_v', 'mc_u', 'mc_y', 'mc_b', 'mc_l', 'mc_start_sent', 'mc_q_count',
                'mc_grammar', 'mc_diff', 'mc_timer',
                # 朗讀題篩選
                'rt_v', 'rt_u', 'rt_y', 'rt_b', 'rt_l', 'rt_start_sent', 'rt_q_count',
                # 拼單字篩選
                'vt_v', 'vt_u', 'vt_y', 'vt_b', 'vt_l', 'vt_start_sent', 'vt_q_count',
                'vt_mode', 'vt_timer', 'vt_extra',
                # 閱讀單句篩選
                'rmt_v', 'rmt_u', 'rmt_y', 'rmt_b', 'rmt_l', 'rmt_start', 'rmt_count',
                'rmt_grammar', 'rmt_diff', 'rmt_timer',
                # 班級/學生/日期
                't1_group', 't1_mode', 't1_stu', 't1_start', 't1_end',
                # 參考學生
                't1_ref_stu', 't1_ref_logic', 't1_ref_n',
            ]:
                st.session_state.pop(k, None)

        # ══════════════════════════════════════════════════════════════════
        # 區塊一：發布新任務
        # ══════════════════════════════════════════════════════════════════
        st.subheader("📢 發布新任務")

        # ── 基本設定 ──────────────────────────────────────────────────────
        all_groups     = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique().tolist())
        group_opts_t1  = [_group_label(g) for g in all_groups]
        group_map_t1   = {_group_label(g): g for g in all_groups}
        sel_groups_lbl = st.multiselect("目標班級/分組（可複選）", group_opts_t1, default=[], key="t1_group")
        target_groups  = [group_map_t1[l] for l in sel_groups_lbl if l in group_map_t1]

        # 指派對象：依選取班級合併學生名單
        if target_groups:
            group_members = sorted(df_s[df_s['分組'].isin(target_groups)]['姓名'].tolist())
        else:
            group_members = []

        target_mode = st.radio("指派對象", ["全班", "指定學生"], horizontal=True, key="t1_mode")
        if target_mode == "指定學生":
            target_students_t1 = st.multiselect("選擇學生（可複選）", group_members, default=group_members, key="t1_stu")
        else:
            target_students_t1 = group_members

        # 寫入任務時記錄所有選取班級
        target_group = ",".join(target_groups) if target_groups else ""

        # 開始／結束日期
        dc1, dc2 = st.columns(2)
        now_tw_t1  = get_now()
        date_start = dc1.date_input("📅 開始日期", value=now_tw_t1.date(), key="t1_start")
        date_end   = dc2.date_input("📅 結束日期", value=now_tw_t1.date() + timedelta(days=7), key="t1_end")

        # ── 題目範圍篩選（選填） ──────────────────────────────────────────
        # ── 重組題範圍（選填） ────────────────────────────────────────────
        include_q = st.checkbox("✏️ 加入重組題", value=False, key="t1_inc_q")
        df_t1_final = pd.DataFrame()

        if include_q:
            if df_q.empty:
                st.warning("重組工作表尚無資料。")
            else:
                st.markdown("**⚙️ 重組題範圍**（空白 = 全部適用）")
                tc = st.columns(5)
                t1v = tc[0].multiselect("版本",  sorted(df_q["版本"].unique()), key="t1_v")
                _t1v_filter = df_q["版本"].isin(t1v) if t1v else pd.Series([True]*len(df_q), index=df_q.index)
                t1u = tc[1].multiselect("單元",  sorted(df_q[_t1v_filter]["單元"].unique()), key="t1_u")
                _t1u_filter = df_q["單元"].isin(t1u) if t1u else pd.Series([True]*len(df_q), index=df_q.index)
                t1y = tc[2].multiselect("年度",  sorted(df_q[_t1v_filter & _t1u_filter]["年度"].unique()), key="t1_y")
                _t1y_filter = df_q["年度"].isin(t1y) if t1y else pd.Series([True]*len(df_q), index=df_q.index)
                t1b = tc[3].multiselect("冊編號", sorted(df_q[_t1v_filter & _t1u_filter & _t1y_filter]["冊編號"].unique()), key="t1_b")
                _t1b_filter = df_q["冊編號"].isin(t1b) if t1b else pd.Series([True]*len(df_q), index=df_q.index)
                t1l = tc[4].multiselect("課編號", sorted(df_q[_t1v_filter & _t1u_filter & _t1y_filter & _t1b_filter]["課編號"].unique()), key="t1_l")

                df_t1_scope = df_q[
                    _t1v_filter & _t1u_filter & _t1y_filter & _t1b_filter &
                    (df_q["課編號"].isin(t1l) if t1l else pd.Series([True]*len(df_q), index=df_q.index))
                ].copy()

                extra_cols = st.columns(2)
                if "文法" in df_t1_scope.columns:
                    gram_opts = ["（不限）"] + sorted([v for v in df_t1_scope["文法"].unique() if v and v != ""])
                    t1_gram = extra_cols[0].selectbox("文法（選填）", gram_opts, key="t1_grammar")
                    if t1_gram != "（不限）":
                        df_t1_scope = df_t1_scope[df_t1_scope["文法"] == t1_gram]
                if "難度" in df_t1_scope.columns:
                    diff_opts = sorted([v for v in df_t1_scope["難度"].unique() if v and v != ""])
                    t1_diff = extra_cols[1].multiselect("難度（可複選，空白 = 不限）", diff_opts, key="t1_diff")
                    if t1_diff:
                        df_t1_scope = df_t1_scope[df_t1_scope["難度"].isin(t1_diff)]

                df_t1_scope["題目ID"] = _rowmap(df_t1_scope, lambda r: f"{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                total_in_scope = len(df_t1_scope)

                sc1, sc2 = st.columns(2)
                all_sent_nums = sorted(df_t1_scope["句編號"].unique(), key=lambda x: int(x) if str(x).isdigit() else 0)
                t1_start_sent = sc1.selectbox("🔢 起始句編號", ["（不限）"] + list(all_sent_nums), key="t1_start_sent") if all_sent_nums else None
                _qc_default("t1_q_count", total_in_scope)
                t1_q_count    = sc2.number_input("🔢 題目數量（預設全部）", min_value=0, max_value=max(total_in_scope, 1), key="t1_q_count")

                if t1_start_sent and t1_start_sent != "（不限）":
                    df_t1_scope["_num"] = pd.to_numeric(df_t1_scope["句編號"], errors="coerce").fillna(0)
                    df_t1_scope = df_t1_scope[df_t1_scope["_num"] >= int(t1_start_sent)].sort_values("_num").copy()
                if t1_q_count > 0:
                    df_t1_scope = df_t1_scope.head(int(t1_q_count)).copy()
                st.caption(f"📚 範圍 {total_in_scope} 題 → 篩選後 {len(df_t1_scope)} 題")

                df_t1_final = df_t1_scope.copy()
                with st.expander(f"📋 預覽重組題清單（{len(df_t1_final)} 題）", expanded=False):
                    prev = [c for c in ["句編號", "重組中文題目", "題目ID"] if c in df_t1_final.columns]
                    st.dataframe(df_t1_final[prev], use_container_width=True)
        else:
            t1v = t1u = t1y = t1b = t1l = ""

        st.divider()

        # ── 單選題範圍（選填） ────────────────────────────────────────────
        include_mcq = st.checkbox("🔵 加入單選題", value=False, key="t1_inc_mcq")
        df_mcq_final = pd.DataFrame()

        if include_mcq:
            if df_mcq.empty:
                st.warning("單選工作表尚無資料。")
            else:
                st.markdown("**⚙️ 單選題範圍**（空白 = 全部適用）")
                mc = st.columns(5)
                mv = mc[0].multiselect("版本",  sorted(df_mcq["版本"].unique()), key="mc_v")
                _mv_filter = df_mcq["版本"].isin(mv) if mv else pd.Series([True]*len(df_mcq), index=df_mcq.index)
                mu = mc[1].multiselect("單元",  sorted(df_mcq[_mv_filter]["單元"].unique()), key="mc_u")
                _mu_filter = df_mcq["單元"].isin(mu) if mu else pd.Series([True]*len(df_mcq), index=df_mcq.index)
                my = mc[2].multiselect("年度",  sorted(df_mcq[_mv_filter & _mu_filter]["年度"].unique()), key="mc_y")
                _my_filter = df_mcq["年度"].isin(my) if my else pd.Series([True]*len(df_mcq), index=df_mcq.index)
                mb = mc[3].multiselect("冊編號", sorted(df_mcq[_mv_filter & _mu_filter & _my_filter]["冊編號"].unique()), key="mc_b")
                _mb_filter = df_mcq["冊編號"].isin(mb) if mb else pd.Series([True]*len(df_mcq), index=df_mcq.index)
                ml = mc[4].multiselect("課編號", sorted(df_mcq[_mv_filter & _mu_filter & _my_filter & _mb_filter]["課編號"].unique()), key="mc_l")

                df_mcq_scope = df_mcq[
                    _mv_filter & _mu_filter & _my_filter & _mb_filter &
                    (df_mcq["課編號"].isin(ml) if ml else pd.Series([True]*len(df_mcq), index=df_mcq.index))
                ].copy()

                # 學校（可複選，空白 = 全部）
                if "學校" in df_mcq_scope.columns:
                    mc_school_opts = sorted([v for v in df_mcq_scope["學校"].unique() if v and v != ""])
                    if mc_school_opts:
                        mc_school = st.multiselect("🏫 學校（可複選，空白 = 全部）", mc_school_opts, key="mc_school")
                        if mc_school:
                            df_mcq_scope = df_mcq_scope[df_mcq_scope["學校"].isin(mc_school)]
                # V2.9.542：卷別（校用卷 A/B/C 卷；可複選，空白 = 全部）
                if "卷別" in df_mcq_scope.columns:
                    mc_paper_opts = sorted([v for v in df_mcq_scope["卷別"].unique() if v and v != ""])
                    if mc_paper_opts:
                        mc_paper = st.multiselect("📄 卷別（可複選，空白 = 全部）", mc_paper_opts, key="mc_paper")
                        if mc_paper:
                            df_mcq_scope = df_mcq_scope[df_mcq_scope["卷別"].isin(mc_paper)]
                mc_total_before = len(df_mcq_scope)  # 文法/難度篩選前的總題數

                mc_extra = st.columns(2)
                if "文法" in df_mcq_scope.columns:
                    mc_gram_opts = ["（不限）"] + sorted([v for v in df_mcq_scope["文法"].unique() if v and v != ""])
                    mc_gram = mc_extra[0].selectbox("文法（選填）", mc_gram_opts, key="mc_grammar")
                    if mc_gram != "（不限）":
                        df_mcq_scope = df_mcq_scope[df_mcq_scope["文法"] == mc_gram]
                if "難度" in df_mcq_scope.columns:
                    mc_diff_opts = sorted([v for v in df_mcq_scope["難度"].unique() if v and v != ""])
                    mc_diff = mc_extra[1].multiselect("難度（可複選，空白 = 不限）", mc_diff_opts, key="mc_diff")
                    if mc_diff:
                        df_mcq_scope = df_mcq_scope[df_mcq_scope["難度"].isin(mc_diff)]

                df_mcq_scope["題目ID"] = _rowmap(df_mcq_scope, lambda r: f"{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                mc_total = len(df_mcq_scope)
                mcs1, mcs2 = st.columns(2)
                mc_sent_opts = sorted(df_mcq_scope["句編號"].unique(), key=lambda x: int(x) if str(x).isdigit() else 0)
                mc_start = mcs1.selectbox("🔢 起始句編號", ["（不限）"] + list(mc_sent_opts), key="mc_start_sent") if mc_sent_opts else None
                _qc_default("mc_q_count", mc_total)
                mc_count = mcs2.number_input("🔢 題目數量（預設全部）", 0, max(mc_total,1), key="mc_q_count")
                # V2.9.543：單選每題作答時間
                st.number_input("⏱️ 每題作答時間（秒，0 = 不限）", 0, 600, 0, step=5, key="mc_timer")

                if mc_start and mc_start != "（不限）":
                    df_mcq_scope["_num"] = pd.to_numeric(df_mcq_scope["句編號"], errors="coerce").fillna(0)
                    df_mcq_scope = df_mcq_scope[df_mcq_scope["_num"] >= int(mc_start)].sort_values("_num").copy()
                if mc_count > 0:
                    df_mcq_scope = df_mcq_scope.head(int(mc_count)).copy()

                df_mcq_final = df_mcq_scope.copy()
                st.caption(f"📚 範圍 {mc_total_before} 題 → 篩選後 {len(df_mcq_final)} 題")
                with st.expander(f"📋 預覽單選題清單（{len(df_mcq_final)} 題）", expanded=False):
                    prev = [c for c in ["句編號", "單選題目", "題目ID"] if c in df_mcq_final.columns]
                    st.dataframe(df_mcq_final[prev], use_container_width=True)

        st.divider()

        # ── 參考學生錯題篩選（重組＋單選共用） ───────────────────────────
        ref_students = []
        if not df_t1_final.empty or not df_mcq_final.empty:
            st.markdown("**👥 參考學生錯題（選填）**")
            ref_col1, ref_col2, ref_col3 = st.columns(3)
            all_students  = sorted(df_s[~df_s["分組"].isin(["ADMIN","TEACHER"])]["姓名"].tolist())
            ref_students  = ref_col1.multiselect("參考學生（可複選）", all_students, key="t1_ref_stu")
            ref_logic     = ref_col2.selectbox("篩選邏輯", ["OR：任一人答錯過", "AND：所有人都答錯過"], key="t1_ref_logic")
            ref_min_err   = ref_col3.number_input("合計答錯次數 ≥", min_value=1, max_value=20, value=1, key="t1_ref_n")

        st.divider()


        # ── 朗讀題目範圍（選填） ──────────────────────────────────────────
        include_reading = st.checkbox("🎤 加入朗讀題", key="t1_inc_reading")
        df_r_final = pd.DataFrame()

        if include_reading:
            if df_r.empty:
                st.warning("reading 工作表尚無資料，無法加入朗讀題。")
            else:
                df_r2 = df_r.copy()
                if '題目ID' not in df_r2.columns:
                    df_r2['題目ID'] = _rowmap(df_r2, lambda r: f"R_{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")
                if '單元' not in df_r2.columns:
                    df_r2['單元'] = '朗讀'

                st.markdown("**⚙️ 朗讀題範圍**（空白 = 全部適用）")
                rc_ = st.columns(5)
                rv_ = rc_[0].multiselect("版本",  sorted(df_r2['版本'].unique()), key="rt_v")
                _rv_filter = df_r2["版本"].isin(rv_) if rv_ else pd.Series([True]*len(df_r2), index=df_r2.index)
                ru_ = rc_[1].multiselect("單元",  sorted(df_r2[_rv_filter]['單元'].unique()), key="rt_u")
                _ru_filter = df_r2["單元"].isin(ru_) if ru_ else pd.Series([True]*len(df_r2), index=df_r2.index)
                ry_ = rc_[2].multiselect("年度",  sorted(df_r2[_rv_filter & _ru_filter]['年度'].unique()), key="rt_y")
                _ry_filter = df_r2["年度"].isin(ry_) if ry_ else pd.Series([True]*len(df_r2), index=df_r2.index)
                rb_ = rc_[3].multiselect("冊編號", sorted(df_r2[_rv_filter & _ru_filter & _ry_filter]['冊編號'].unique()), key="rt_b")
                _rb_filter = df_r2["冊編號"].isin(rb_) if rb_ else pd.Series([True]*len(df_r2), index=df_r2.index)
                rl_ = rc_[4].multiselect("課編號", sorted(df_r2[_rv_filter & _ru_filter & _ry_filter & _rb_filter]['課編號'].unique()), key="rt_l")

                df_r_final = df_r2[
                    _rv_filter & _ru_filter & _ry_filter & _rb_filter &
                    (df_r2['課編號'].isin(rl_) if rl_ else pd.Series([True]*len(df_r2), index=df_r2.index))
                ].copy()

                # 文法／難度篩選（選填）
                r_extra = st.columns(2)
                if '文法' in df_r_final.columns:
                    r_gram_opts = ["（不限）"] + sorted([v for v in df_r_final['文法'].unique() if v and v != ''])
                    r_gram = r_extra[0].selectbox("文法（選填）", r_gram_opts, key="rt_grammar")
                    if r_gram != "（不限）":
                        df_r_final = df_r_final[df_r_final['文法'] == r_gram]
                if '難度' in df_r_final.columns:
                    r_diff_opts = sorted([v for v in df_r_final['難度'].unique() if v and v != ''])
                    r_diff = r_extra[1].multiselect("難度（可複選，空白 = 不限）", r_diff_opts, key="rt_diff")
                    if r_diff:
                        df_r_final = df_r_final[df_r_final['難度'].isin(r_diff)]

                r_total = len(df_r_final)
                # 朗讀總題數已下移合併

                # 起始句編號 & 題目數量
                rs1, rs2 = st.columns(2)
                r_sent_opts = sorted(df_r_final['句編號'].unique(), key=lambda x: int(x) if str(x).isdigit() else 0) if '句編號' in df_r_final.columns else []
                r_start_sent = rs1.selectbox("🔢 起始句編號", ["（不限）"] + list(r_sent_opts), key="rt_start_sent") if r_sent_opts else None
                _qc_default("rt_q_count", r_total)
                r_q_count    = rs2.number_input("🔢 題目數量（預設全部）", min_value=0, max_value=max(r_total, 1), key="rt_q_count")

                # 套用起始句與數量
                if r_start_sent and r_start_sent != "（不限）" and '句編號' in df_r_final.columns:
                    df_r_final['_num'] = pd.to_numeric(df_r_final['句編號'], errors='coerce').fillna(0)
                    df_r_final = df_r_final[df_r_final['_num'] >= int(r_start_sent)].sort_values('_num').copy()
                if r_q_count > 0:
                    df_r_final = df_r_final.head(int(r_q_count)).copy()
                st.caption(f"📚 範圍 {r_total} 題 → 篩選後 {len(df_r_final)} 題")

                preview_r_cols = [c for c in ['句編號', '朗讀句子', '英文句子', '題目ID'] if c in df_r_final.columns]
                with st.expander(f"📋 預覽朗讀清單（{len(df_r_final)} 題）", expanded=False):
                    st.dataframe(df_r_final[preview_r_cols], use_container_width=True)

        st.divider()

        # ── 單字重組範圍（選填） ──────────────────────────────────────────
        include_vocab = st.checkbox("🔤 加入單字重組題", key="t1_inc_vocab")
        df_v_final = pd.DataFrame()

        if include_vocab:
            if df_v.empty:
                st.warning("vocab 工作表尚無資料，無法加入單字題。")
            else:
                df_v2 = df_v.copy()
                if '題目ID' not in df_v2.columns:
                    df_v2['題目ID'] = _rowmap(df_v2, lambda r: f"V_{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")

                st.markdown("**⚙️ 單字題範圍**（空白 = 全部適用）")
                vc_ = st.columns(5)
                vv_ = vc_[0].multiselect("版本",  sorted(df_v2['版本'].unique()), key="vt_v")
                _vv_filter = df_v2["版本"].isin(vv_) if vv_ else pd.Series([True]*len(df_v2), index=df_v2.index)
                vu_ = vc_[1].multiselect("單元",  sorted(df_v2[_vv_filter]['單元'].unique()) if '單元' in df_v2.columns else ['單字'], key="vt_u")
                _vu_filter = df_v2["單元"].isin(vu_) if (vu_ and '單元' in df_v2.columns) else pd.Series([True]*len(df_v2), index=df_v2.index)
                vy_ = vc_[2].multiselect("年度",  sorted(df_v2[_vv_filter & _vu_filter]['年度'].unique()), key="vt_y")
                _vy_filter = df_v2["年度"].isin(vy_) if vy_ else pd.Series([True]*len(df_v2), index=df_v2.index)
                vb_ = vc_[3].multiselect("冊編號", sorted(df_v2[_vv_filter & _vu_filter & _vy_filter]['冊編號'].unique()), key="vt_b")
                _vb_filter = df_v2["冊編號"].isin(vb_) if vb_ else pd.Series([True]*len(df_v2), index=df_v2.index)
                vl_ = vc_[4].multiselect("課編號", sorted(df_v2[_vv_filter & _vu_filter & _vy_filter & _vb_filter]['課編號'].unique()), key="vt_l")

                df_v_scope_t1 = df_v2[
                    _vv_filter & _vu_filter & _vy_filter & _vb_filter &
                    (df_v2['課編號'].isin(vl_) if vl_ else pd.Series([True]*len(df_v2), index=df_v2.index))
                ].copy()

                # 文法／難度篩選（選填）
                v_extra = st.columns(2)
                if '文法' in df_v_scope_t1.columns:
                    v_gram_opts = ["（不限）"] + sorted([v for v in df_v_scope_t1['文法'].unique() if v and v != ''])
                    v_gram = v_extra[0].selectbox("文法（選填）", v_gram_opts, key="vt_grammar")
                    if v_gram != "（不限）":
                        df_v_scope_t1 = df_v_scope_t1[df_v_scope_t1['文法'] == v_gram]
                if '難度' in df_v_scope_t1.columns:
                    v_diff_opts = sorted([v for v in df_v_scope_t1['難度'].unique() if v and v != ''])
                    v_diff = v_extra[1].multiselect("難度（可複選，空白 = 不限）", v_diff_opts, key="vt_diff")
                    if v_diff:
                        df_v_scope_t1 = df_v_scope_t1[df_v_scope_t1['難度'].isin(v_diff)]

                v_total = len(df_v_scope_t1)
                # 拼單字總題數已下移合併

                vs1, vs2 = st.columns(2)
                v_sent_opts = sorted(df_v_scope_t1['句編號'].unique(), key=lambda x: int(x) if str(x).isdigit() else 0) if '句編號' in df_v_scope_t1.columns else []
                vt_start = vs1.selectbox("🔢 起始句編號", ["（不限）"] + list(v_sent_opts), key="vt_start_sent") if v_sent_opts else None
                _qc_default("vt_q_count", v_total)
                vt_count = vs2.number_input("🔢 題目數量（預設全部）", 0, max(v_total, 1), key="vt_q_count")

                if vt_start and vt_start != "（不限）" and '句編號' in df_v_scope_t1.columns:
                    df_v_scope_t1['_num'] = pd.to_numeric(df_v_scope_t1['句編號'], errors='coerce').fillna(0)
                    df_v_scope_t1 = df_v_scope_t1[df_v_scope_t1['_num'] >= int(vt_start)].sort_values('_num').copy()
                if vt_count > 0:
                    df_v_scope_t1 = df_v_scope_t1.head(int(vt_count)).copy()

                # 難度設定
                vm1, vm2, vm3 = st.columns(3)
                vt_mode  = vm1.selectbox("模式鎖定", ["學生自選", "拆字母", "鍵盤"], key="vt_mode")
                vt_timer = vm2.number_input("限時（秒，0=不限）", 0, 300, VT_Q_LIMIT, key="vt_timer")
                vt_extra = vm3.number_input("干擾字母數", 0, 10, 0, key="vt_extra")

                st.caption(f"📚 範圍 {v_total} 題 → 篩選後 {len(df_v_scope_t1)} 題")
                df_v_final = df_v_scope_t1.copy()

                preview_v_cols = [c for c in ['句編號', '中文意思', '英文單字', '題目ID'] if c in df_v_final.columns]
                with st.expander(f"📋 預覽單字清單（{len(df_v_final)} 題）", expanded=False):
                    st.dataframe(df_v_final[preview_v_cols], use_container_width=True)

        st.divider()

        # ── 閱讀單句範圍（選填） ──────────────────────────────────────────
        include_rm = st.checkbox("📖 加入閱讀單句題", key="t1_inc_rm")
        if include_rm and not df_rm.empty:
            # 閱讀單句篩選（已有）
            pass

        # ── 聽力句子重組 ───────────────────────────────────────────────────────
        include_ls = st.checkbox("🎧 加入聽力句子重組題", key="t1_inc_ls")
        df_ls_final = pd.DataFrame()
        if include_ls and not df_ls.empty:
            st.markdown("**🎧 聽力句子重組出題範圍**")
            lsc_ = st.columns(5)
            lsv_opts = [""] + sorted(df_ls['版本'].unique().tolist())
            lsv_ = lsc_[0].selectbox("版本", lsv_opts, key="lst_v")
            ls_src = df_ls[df_ls['版本'] == lsv_] if lsv_ else df_ls
            lsu_opts = [""] + sorted(ls_src['單元'].unique().tolist()) if '單元' in ls_src.columns else [""]
            lsu_ = lsc_[1].selectbox("單元", lsu_opts, key="lst_u")
            ls_src2 = ls_src[ls_src['單元'] == lsu_] if lsu_ and '單元' in ls_src.columns else ls_src
            lsy_opts = [""] + sorted(ls_src2['年度'].unique().tolist())
            lsy_ = lsc_[2].selectbox("年度", lsy_opts, key="lst_y")
            ls_src3 = ls_src2[ls_src2['年度'] == lsy_] if lsy_ else ls_src2
            lsb_opts = [""] + sorted(ls_src3['冊編號'].unique().tolist())
            lsb_ = lsc_[3].selectbox("冊編號", lsb_opts, key="lst_b")
            ls_src4 = ls_src3[ls_src3['冊編號'] == lsb_] if lsb_ else ls_src3
            lsl_opts = [""] + sorted(ls_src4['課編號'].unique().tolist())
            lsl_ = lsc_[4].selectbox("課編號", lsl_opts, key="lst_l")
            ls_src5 = ls_src4[ls_src4['課編號'] == lsl_] if lsl_ else ls_src4
            ls_total = len(ls_src5)
            df_ls_final = ls_src5.sample(frac=1).reset_index(drop=True)
            st.caption(f"📚 範圍 {ls_total} 題 → 篩選後 {len(df_ls_final)} 題")
        include_lp = st.checkbox("🎧 加入聽力音標題", key="t1_inc_lp")
        df_lp_final = pd.DataFrame()  # 預設空值
        if include_lp and not df_lp.empty:

            st.markdown("**🎧 聽力音標出題範圍**")
            lpc_ = st.columns(4)
            lpv_opts = [""] + sorted(df_lp['版本'].unique().tolist())
            lpv_ = lpc_[0].selectbox("版本", lpv_opts, key="lpt_v")
            lp_src = df_lp[df_lp['版本'] == lpv_] if lpv_ else df_lp
            lpu_opts = [""] + sorted(lp_src['單元'].unique().tolist())
            lpu_ = lpc_[1].selectbox("單元", lpu_opts, key="lpt_u")
            lp_src2 = lp_src[lp_src['單元'] == lpu_] if lpu_ else lp_src
            lpg_opts = [""] + sorted(lp_src2['組編號'].unique().tolist())
            lpg_ = lpc_[2].selectbox("組編號", lpg_opts, key="lpt_g")
            lp_src3 = lp_src2[lp_src2['組編號'] == lpg_] if lpg_ else lp_src2
            lp_total = len(lp_src3)
            lp_count = lpc_[3].number_input("題數", min_value=0, max_value=max(lp_total, 1), value=lp_total, key="lpt_count")
            df_lp_final = lp_src3.head(int(lp_count)).copy() if lp_count > 0 else lp_src3.copy()
            df_lp_final = df_lp_final.sample(frac=1).reset_index(drop=True)  # 隨機排列（無固定種子）
            st.caption(f"📚 範圍 {lp_total} 題 → 篩選後 {len(df_lp_final)} 題")
        else:
            df_lp_final = pd.DataFrame()
        df_rm_final = pd.DataFrame()

        if include_rm:
            if df_rm.empty:
                st.warning("閱讀單句工作表尚無資料，無法加入閱讀單句題。")
            else:
                df_rm2 = df_rm.copy()
                if '題目ID' not in df_rm2.columns:
                    df_rm2['題目ID'] = _rowmap(df_rm2, lambda r: f"RM_{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")

                st.markdown("**⚙️ 閱讀單句範圍**")
                rmc_ = st.columns(5)
                rmv_ = rmc_[0].selectbox("版本",  sorted(df_rm2['版本'].unique()), key="rmt_v")
                rmu_src = df_rm2[df_rm2['版本'] == rmv_]
                rmu_ = rmc_[1].selectbox("單元",  sorted(rmu_src['單元'].unique()) if '單元' in rmu_src.columns else ['閱讀'], key="rmt_u")
                rmy_src = rmu_src[rmu_src['單元'] == rmu_] if '單元' in rmu_src.columns else rmu_src
                rmy_ = rmc_[2].selectbox("年度",  sorted(rmy_src['年度'].unique()), key="rmt_y")
                rmb_src = rmy_src[rmy_src['年度'] == rmy_]
                rmb_ = rmc_[3].selectbox("冊編號", sorted(rmb_src['冊編號'].unique()), key="rmt_b")
                rml_src = rmb_src[rmb_src['冊編號'] == rmb_]
                rml_ = rmc_[4].selectbox("課編號", sorted(rml_src['課編號'].unique()), key="rmt_l")

                df_rm_scope = rml_src[rml_src['課編號'] == rml_].copy()

                # 學校（可複選，空白 = 全部）
                if '學校' in df_rm_scope.columns:
                    rm_school_opts = sorted([v for v in df_rm_scope['學校'].unique() if v and v != ''])
                    if rm_school_opts:
                        rm_school = st.multiselect("🏫 學校（可複選，空白 = 全部）", rm_school_opts, key="rmt_school")
                        if rm_school:
                            df_rm_scope = df_rm_scope[df_rm_scope['學校'].isin(rm_school)]
                # V2.9.542：卷別（校用卷 A/B/C 卷；可複選，空白 = 全部）
                if '卷別' in df_rm_scope.columns:
                    rm_paper_opts = sorted([v for v in df_rm_scope['卷別'].unique() if v and v != ''])
                    if rm_paper_opts:
                        rm_paper = st.multiselect("📄 卷別（可複選，空白 = 全部）", rm_paper_opts, key="rmt_paper")
                        if rm_paper:
                            df_rm_scope = df_rm_scope[df_rm_scope['卷別'].isin(rm_paper)]

                # 文法／難度篩選
                rm_extra = st.columns(2)
                if '文法' in df_rm_scope.columns:
                    rm_gram_opts = ["（不限）"] + sorted([v for v in df_rm_scope['文法'].unique() if v and v != ''])
                    rm_gram = rm_extra[0].selectbox("文法（選填）", rm_gram_opts, key="rmt_grammar")
                    if rm_gram != "（不限）":
                        df_rm_scope = df_rm_scope[df_rm_scope['文法'] == rm_gram]
                if '難度' in df_rm_scope.columns:
                    rm_diff_opts = sorted([v for v in df_rm_scope['難度'].unique() if v and v != ''])
                    rm_diff = rm_extra[1].multiselect("難度（可複選，空白 = 不限）", rm_diff_opts, key="rmt_diff")
                    if rm_diff:
                        df_rm_scope = df_rm_scope[df_rm_scope['難度'].isin(rm_diff)]

                rm_total = len(df_rm_scope)
                rms1, rms2 = st.columns(2)
                rm_sent_opts = sorted(df_rm_scope['句編號'].unique(), key=lambda x: int(x) if str(x).isdigit() else 0) if '句編號' in df_rm_scope.columns else []
                rm_start = rms1.selectbox("🔢 起始句編號", ["（不限）"] + list(rm_sent_opts), key="rmt_start") if rm_sent_opts else None
                _qc_default("rmt_count", rm_total)
                rm_count = rms2.number_input("🔢 題目數量（預設全部）", 0, max(rm_total,1), key="rmt_count")
                # V2.9.543：閱讀每個題組（整篇文章）的作答時間；沒有題組的題目每題各自計時
                st.number_input("⏱️ 每個題組作答時間（秒，0 = 不限；整篇所有小題共用）", 0, 3600, 0, step=30, key="rmt_timer")

                if rm_start and rm_start != "（不限）" and '句編號' in df_rm_scope.columns:
                    df_rm_scope['_num'] = pd.to_numeric(df_rm_scope['句編號'], errors='coerce').fillna(0)
                    df_rm_scope = df_rm_scope[df_rm_scope['_num'] >= int(rm_start)].sort_values('_num').copy()
                if rm_count > 0:
                    df_rm_scope = df_rm_scope.head(int(rm_count)).copy()

                df_rm_final = df_rm_scope.copy()
                st.caption(f"📚 範圍 {rm_total} 題 → 篩選後 {len(df_rm_final)} 題")

                preview_rm_cols = [c for c in ['句編號', '題目', '選項A', '選項B', '選項C', '選項D', '正確選項列出'] if c in df_rm_final.columns]
                with st.expander(f"📋 預覽閱讀單句清單（{len(df_rm_final)} 題）", expanded=False):
                    st.dataframe(df_rm_final[preview_rm_cols], use_container_width=True)

        st.divider()

        # 合計摘要表（按計算鍵後才更新）
        st.divider()
        _calc_col1, _calc_col2 = st.columns([3, 1])
        _calc_col1.markdown("**📊 確認題數後再發布**")
        _do_calc = _calc_col2.button("🔢 計算題數", use_container_width=True, key="t1_calc")

        if _do_calc:
            st.session_state['_t1_summary'] = {
                '重組': len(df_t1_final),
                '單選': len(df_mcq_final),
                '朗讀': len(df_r_final),
                '拼單字': len(df_v_final),
                '閱讀': len(df_rm_final),
                '聽力音標': len(df_lp_final),
                '聽力重組': len(df_ls_final),
            }

        _summary = st.session_state.get('_t1_summary')
        if _summary:
            _summary_cols = st.columns(7)
            _icons = ["✏️ 重組","🔵 單選","🎤 朗讀","🔤 拼單字","📖 閱讀","🎧 聽力音標","🎧 聽力重組"]
            _keys  = ["重組","單選","朗讀","拼單字","閱讀","聽力音標","聽力重組"]
            for _ci, (_lbl, _k) in enumerate(zip(_icons, _keys)):
                _summary_cols[_ci].metric(_lbl, f"{_summary.get(_k, 0)} 題")
            total_q = sum(_summary.values())
            st.info(f"📊 本次任務合計：**{total_q} 題**　（重組 {_summary.get('重組',0)} ＋ 單選 {_summary.get('單選',0)} ＋ 朗讀 {_summary.get('朗讀',0)} ＋ 拼單字 {_summary.get('拼單字',0)} ＋ 閱讀單句 {_summary.get('閱讀',0)} ＋ 聽力音標 {_summary.get('聽力音標',0)} ＋ 聽力重組 {_summary.get('聽力重組',0)}）")
        else:
            st.caption("← 點「計算題數」確認出題範圍")

        if st.button("🚀 確認發布任務", use_container_width=True, type="primary"):
            # 清除舊的成功訊息
            st.session_state.pop('_publish_success', None)
            if not target_groups:
                st.error("❌ 請至少選擇一個目標班級")
            elif not include_q and not include_mcq and not include_reading and not include_vocab and not include_rm and not include_lp and not include_ls:
                st.error("❌ 請至少勾選一種題型")
            elif df_t1_final.empty and df_mcq_final.empty and df_r_final.empty and df_v_final.empty and df_rm_final.empty and df_lp_final.empty and df_ls_final.empty:
                st.error("❌ 目前無符合條件的題目，請調整篩選條件")
            elif not target_students_t1:
                st.error("❌ 請至少選擇一位學生")
            elif date_end < date_start:
                st.error("❌ 結束日期不能早於開始日期")
            else:
                q_ids   = df_t1_final['題目ID'].tolist()  if (not df_t1_final.empty  and '題目ID' in df_t1_final.columns)  else []
                mcq_ids = df_mcq_final['題目ID'].tolist() if (not df_mcq_final.empty and '題目ID' in df_mcq_final.columns) else []
                r_ids   = df_r_final['題目ID'].tolist()   if (not df_r_final.empty   and '題目ID' in df_r_final.columns)   else []
                v_ids   = df_v_final['題目ID'].tolist()   if (not df_v_final.empty   and '題目ID' in df_v_final.columns)   else []
                rm_ids  = df_rm_final['題目ID'].tolist()  if (not df_rm_final.empty  and '題目ID' in df_rm_final.columns)  else []
                lp_ids  = [_get_lp_qid(r) for _, r in df_lp_final.iterrows()] if not df_lp_final.empty else []
                ls_ids  = [_get_ls_qid(r) for _, r in df_ls_final.iterrows()] if not df_ls_final.empty else []
                all_ids = q_ids + mcq_ids + r_ids + v_ids + rm_ids + lp_ids + ls_ids

                has_q   = bool(q_ids)
                has_mcq = bool(mcq_ids)
                has_r   = bool(r_ids)
                has_v   = bool(v_ids)
                has_rm  = bool(rm_ids)
                has_lp  = bool(lp_ids)
                has_ls  = bool(ls_ids)
                if has_ls and not has_q and not has_mcq and not has_r and not has_v and not has_rm and not has_lp:
                    task_type = "聽力重組"
                elif has_lp and not has_q and not has_mcq and not has_r and not has_v and not has_rm and not has_ls:
                    task_type = "聽力音標"
                elif has_rm and not has_q and not has_mcq and not has_r and not has_v and not has_lp:
                    task_type = "閱讀單句"
                elif has_r and not has_q and not has_mcq and not has_v and not has_rm and not has_lp:
                    task_type = "朗讀"
                elif has_v and not has_q and not has_mcq and not has_r and not has_rm and not has_lp:
                    task_type = "單字"
                elif has_mcq and not has_q and not has_r and not has_v and not has_rm and not has_lp:
                    task_type = "單選"
                elif has_q and not has_mcq and not has_r and not has_v and not has_rm and not has_lp:
                    task_type = "一般"
                else:
                    task_type = "混合"

                # vocab 難度設定存入任務
                vocab_cfg = ""
                if has_v:
                    vt_mode_val  = st.session_state.get('vt_mode', '學生自選')
                    vt_timer_val = st.session_state.get('vt_timer', VT_Q_LIMIT)
                    vt_extra_val = st.session_state.get('vt_extra', 0)
                    vocab_cfg = f"{vt_mode_val}|{vt_timer_val}|{vt_extra_val}"
                # V2.9.543：單選／閱讀作答時間附在「單字設定」後段
                _mc_tl = int(st.session_state.get('mc_timer', 0) or 0) if mcq_ids else 0
                _rm_tl = int(st.session_state.get('rmt_timer', 0) or 0) if rm_ids else 0
                if _mc_tl > 0:
                    vocab_cfg += f"#mc={_mc_tl}"
                if _rm_tl > 0:
                    vocab_cfg += f"#rm={_rm_tl}"

                # 自動產生任務名稱（新格式）
                publish_time = get_now().strftime("%Y-%m-%d_%H:%M")
                teacher_name = st.session_state.user_name
                groups_label = ",".join(target_groups)

                # 取得主要題型的篩選資訊（只顯示一次題型）
                def _make_task_name(ttype, v, u, y, b, l, start, count, groups, teacher, ptime, dstart, dend, schools=None, papers=None):
                    # 格式：題型-單元-版本-年度-冊-課[卷別]-學校-起始題-題數-班級-出題老師-出題戳記-開始日~結束日
                    u_part    = f"-{u}" if u and str(u).strip() else ""
                    # V2.9.542：卷別接在「課」後面（不新增 - 分段，避免影響名稱解析）
                    p_list = [str(p) for p in (papers or []) if str(p).strip()]
                    if p_list:
                        l = f"{l}卷{'、'.join(p_list)}"
                    start_str = f"-起始{start}" if start and start != "（不限）" else ""
                    # 學校用「、」相接（不可用 -，老師名是從 - 分段取出的）；超過 3 校只列前 3 校
                    s_list = [str(s) for s in (schools or []) if str(s).strip()]
                    s_part = ""
                    if s_list:
                        s_part = "-" + ("、".join(s_list) if len(s_list) <= 3 else "、".join(s_list[:3]) + f"等{len(s_list)}校")
                    return f"{ttype}{u_part}-{v}-{y}年-冊{b}-課{l}{s_part}{start_str}-{count}題-{groups}-{teacher}-{ptime}-{dstart}~{dend}"

                if mcq_ids:
                    mv_ = st.session_state.get('mc_v', '')
                    mu_ = st.session_state.get('mc_u', '')
                    my_ = st.session_state.get('mc_y', '')
                    mb_ = st.session_state.get('mc_b', '')
                    ml_ = st.session_state.get('mc_l', '')
                    ms_ = st.session_state.get('mc_start_sent', '')
                    auto_desc = _make_task_name("單選", mv_, mu_, my_, mb_, ml_, ms_, len(mcq_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end),
                                                schools=st.session_state.get('mc_school', []), papers=st.session_state.get('mc_paper', []))
                elif q_ids:
                    auto_desc = _make_task_name("重組", t1v, t1u, t1y, t1b, t1l, st.session_state.get('t1_start_sent',''), len(q_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end))
                elif r_ids:
                    rv_ = st.session_state.get('rt_v', '')
                    ru_ = st.session_state.get('rt_u', '')
                    ry_ = st.session_state.get('rt_y', '')
                    rb_ = st.session_state.get('rt_b', '')
                    rl_ = st.session_state.get('rt_l', '')
                    rs_ = st.session_state.get('rt_start_sent', '')
                    auto_desc = _make_task_name("朗讀", rv_, ru_, ry_, rb_, rl_, rs_, len(r_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end))
                elif v_ids:
                    vv_ = st.session_state.get('vt_v', '')
                    vu_ = st.session_state.get('vt_u', '')
                    vy_ = st.session_state.get('vt_y', '')
                    vb_ = st.session_state.get('vt_b', '')
                    vl_ = st.session_state.get('vt_l', '')
                    vs_ = st.session_state.get('vt_start_sent', '')
                    auto_desc = _make_task_name("拼單字", vv_, vu_, vy_, vb_, vl_, vs_, len(v_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end))
                elif rm_ids:
                    rmv_ = st.session_state.get('rmt_v', '')
                    rmu_ = st.session_state.get('rmt_u', '')
                    rmy_ = st.session_state.get('rmt_y', '')
                    rmb_ = st.session_state.get('rmt_b', '')
                    rml_ = st.session_state.get('rmt_l', '')
                    rms_ = st.session_state.get('rmt_start', '')
                    auto_desc = _make_task_name("閱讀單句", rmv_, rmu_, rmy_, rmb_, rml_, rms_, len(rm_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end),
                                                schools=st.session_state.get('rmt_school', []), papers=st.session_state.get('rmt_paper', []))
                elif lp_ids:
                    lpv_ = st.session_state.get('lpt_v', '')
                    lpu_ = st.session_state.get('lpt_u', '')
                    auto_desc = _make_task_name("聽力音標", lpv_, lpu_, '', '', '', '', len(lp_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end))
                elif ls_ids:
                    lsv_ = st.session_state.get('lst_v', '')
                    lsu_ = st.session_state.get('lst_u', '')
                    lsy_ = st.session_state.get('lst_y', '')
                    lsb_ = st.session_state.get('lst_b', '')
                    lsl_ = st.session_state.get('lst_l', '')
                    auto_desc = _make_task_name("聽力重組", lsv_, lsu_, lsy_, lsb_, lsl_, '', len(ls_ids), groups_label, teacher_name, publish_time, str(date_start), str(date_end))
                else:
                    auto_desc = f"混合任務-{groups_label}-{teacher_name}-{publish_time}-{date_start}~{date_end}"

                # 產生唯一編號：T + 6碼台灣日期 + 3碼流水號（從001計）
                _today_str = get_now().strftime("%y%m%d")  # 台灣時間 yymmdd
                # 查詢今日已有幾個任務（從 df_a 計算）
                import re as _re_tid
                _today_prefix = f"T{_today_str}"
                _existing = [str(r.get('任務編號','') or '') for _, r in df_a.iterrows() if not df_a.empty] if not df_a.empty else []
                _today_cnt = sum(1 for _e in _existing if _e.startswith(_today_prefix))
                task_id = f"T{_today_str}{_today_cnt+1:03d}"
                # 任務名稱前面加編號
                auto_desc = f"[{task_id}] {auto_desc}"

                new_task  = pd.DataFrame([{
                    "建立時間":   get_now().strftime("%Y-%m-%d %H:%M:%S"),
                    "任務名稱":   auto_desc,
                    "任務編號":   task_id,
                    "對象班級":   target_group,
                    "指派學生":   ",".join(target_students_t1),
                    "指派人數":   len(target_students_t1),
                    "內容":       f"{t1v}|{t1u}|{t1y}|{t1b}|{t1l}",
                    "任務說明":   "",
                    "單字設定":   vocab_cfg,
                    "題目數":     len(all_ids),
                    "題目ID清單": ",".join(all_ids),
                    "開始日期":   str(date_start),
                    "結束日期":   str(date_end),
                    "參考學生":   ",".join(ref_students) if ref_students else "",
                    "狀態":       "進行中",
                    "類型":       task_type
                }])
                if append_to_sheet("assignments", new_task):
                    st.success(f"🎉 任務發布成功！共 {len(all_ids)} 題，已指派給 {len(target_students_t1)} 位學生。請至任務列表確認。")
                    st.balloons()
                    st.session_state['_a2_cache_stale'] = True
                    st.session_state['_publish_success'] = f"🎉 任務發布成功！\n任務序號：**{task_id}**\n任務名稱：**{auto_desc}**\n共 {len(all_ids)} 題，已指派給 {len(target_students_t1)} 位學生。"
                    # 立即清空所有篩選 key
                    _clear_keys = [
                        't1_inc_q', 't1_inc_mcq', 't1_inc_reading', 't1_inc_vocab', 't1_inc_rm', 't1_inc_lp',
                        't1_v', 't1_u', 't1_y', 't1_b', 't1_l', 't1_start_sent', 't1_q_count', 't1_grammar', 't1_diff',
                        'mc_v', 'mc_u', 'mc_y', 'mc_b', 'mc_l', 'mc_start_sent', 'mc_q_count', 'mc_grammar', 'mc_diff', 'mc_school', 'mc_paper', 'mc_timer',
                        'rt_v', 'rt_u', 'rt_y', 'rt_b', 'rt_l', 'rt_start_sent', 'rt_q_count',
                        'vt_v', 'vt_u', 'vt_y', 'vt_b', 'vt_l', 'vt_start_sent', 'vt_q_count', 'vt_mode', 'vt_timer', 'vt_extra',
                        'rmt_v', 'rmt_u', 'rmt_y', 'rmt_b', 'rmt_l', 'rmt_start', 'rmt_count', 'rmt_grammar', 'rmt_diff', 'rmt_school', 'rmt_paper', 'rmt_timer',
                        'lpt_v', 'lpt_u', 'lpt_g', 'lpt_count',
                        'lst_v', 'lst_u', 'lst_y', 'lst_b', 'lst_l', 't1_inc_ls',
                        't1_group', 't1_mode', 't1_stu', 't1_start', 't1_end',
                        't1_ref_stu', 't1_ref_logic', 't1_ref_n', '_t1_summary',
                    ]
                    for _k in _clear_keys:
                        st.session_state.pop(_k, None)
                    st.rerun()

        # 顯示發布成功訊息（rerun 後仍然保留）
        if st.session_state.get('_publish_success'):
            st.success(st.session_state['_publish_success'])

        # ══════════════════════════════════════════════════════════════════
        # 區塊二：集合多任務→指派新任務
        # ══════════════════════════════════════════════════════════════════
        st.divider()
        st.subheader("🔗 集合多任務→指派新任務")
        st.caption("從多個任務中篩選題目（聯集），集中讓學生練習錯題或未作答題目")

        df_a_active = df_a[df_a.get('狀態', pd.Series(dtype=str)).fillna('') != '已刪除'].copy() if not df_a.empty else pd.DataFrame()

        if df_a_active.empty:
            st.info("目前尚無任務可選。")
        else:
            task_names_all = _sort_task_names(df_a_active['任務名稱'].tolist()) if '任務名稱' in df_a_active.columns else []

            # ── 步驟1：選擇來源任務 ──────────────────────────────────────
            st.markdown("**① 選擇來源任務（可複選）**")
            sel_src_tasks = st.multiselect(
                "來源任務", task_names_all, default=[], key="combine_src_tasks",
                label_visibility="collapsed"
            )

            if sel_src_tasks:
                # ── 步驟2：篩選條件 ──────────────────────────────────────
                st.markdown("**② 題目篩選條件**")
                c2a, c2b = st.columns(2)
                combine_scope = c2a.radio(
                    "篩選範圍",
                    ["📚 所有題目（聯集）", "❌ 只取曾錯題", "❓ 只取未作答"],
                    key="combine_scope", horizontal=False
                )
                combine_ref_group_opts = ["不限"] + [_group_label(g) for g in sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique())]
                combine_ref_group_map  = {"不限": None, **{_group_label(g): g for g in sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique())}}
                combine_ref_lbl  = c2b.selectbox("參考學生來自班級", combine_ref_group_opts, key="combine_ref_group")
                combine_ref_grp  = combine_ref_group_map.get(combine_ref_lbl)
                if combine_ref_grp:
                    ref_pool = sorted(df_s[df_s['分組'] == combine_ref_grp]['姓名'].tolist())
                else:
                    ref_pool = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['姓名'].tolist())
                combine_ref_stus = st.multiselect("參考哪些學生的作答（預設全選）", ref_pool, key="combine_ref_stus")
                ref_stus = combine_ref_stus if combine_ref_stus else ref_pool

                # ── 收集所有來源任務的題目ID ──────────────────────────────
                all_src_qids = set()
                for tn in sel_src_tasks:
                    row_t = df_a_active[df_a_active['任務名稱'] == tn]
                    if not row_t.empty:
                        ids_str = str(row_t.iloc[0].get('題目ID清單', '') or '')
                        for qid in ids_str.split(','):
                            qid = qid.strip()
                            if qid and qid != 'nan':
                                # 統一格式（去V_前綴）
                                all_src_qids.add(qid[2:] if qid.startswith('V_') else qid)

                # ── 依條件篩選 ────────────────────────────────────────────
                if combine_scope != "📚 所有題目（聯集）" and ref_stus:
                    try:
                        # 用快取的 df_l
                        if not df_l.empty:
                            if df_l.empty: df_l = _get_df_l()
                            df_c_logs = df_l[df_l['姓名'].isin(ref_stus)].copy()
                            df_c_logs['question_id'] = df_c_logs['題目ID'].apply(
                                lambda x: x[2:] if str(x).startswith('V_') else x
                            )
                            answered = set(df_c_logs[~df_c_logs['結果'].str.contains('📖', na=False)]['question_id'].tolist())
                            wrong    = set(df_c_logs[df_c_logs['結果'] == '❌']['question_id'].tolist())
                        else:
                            answered, wrong = set(), set()
                        if combine_scope == "❌ 只取曾錯題":
                            filtered_qids = all_src_qids & wrong
                        else:  # 只取未作答
                            filtered_qids = all_src_qids - answered
                    except:
                        filtered_qids = all_src_qids
                else:
                    filtered_qids = all_src_qids

                st.info(f"📊 來源題目共 {len(all_src_qids)} 題，篩選後 **{len(filtered_qids)} 題**")

                if filtered_qids:
                    # ── 步驟3：指派設定 ───────────────────────────────────
                    st.markdown("**③ 指派設定**")
                    c3a, c3b = st.columns(2)
                    comb_grp_opts = [_group_label(g) for g in sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique())]
                    comb_grp_map  = {_group_label(g): g for g in sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique())}
                    sel_comb_grp_lbls = c3a.multiselect("目標班級", comb_grp_opts, key="combine_target_groups")
                    target_comb_groups = [comb_grp_map[l] for l in sel_comb_grp_lbls if l in comb_grp_map]

                    if target_comb_groups:
                        comb_all_stus = sorted(df_s[df_s['分組'].isin(target_comb_groups)]['姓名'].tolist())
                    else:
                        comb_all_stus = []

                    sel_comb_stus = c3b.multiselect("指派學生（預設全班）", comb_all_stus, key="combine_target_stus")
                    final_comb_stus = sel_comb_stus if sel_comb_stus else comb_all_stus

                    comb_date_col1, comb_date_col2 = st.columns(2)
                    comb_date_start = comb_date_col1.date_input("開始日期", value=get_now().date(), key="combine_date_start")
                    comb_date_end   = comb_date_col2.date_input("結束日期", value=(get_now() + timedelta(days=7)).date(), key="combine_date_end")

                    comb_task_name = st.text_input(
                        "任務名稱（留空自動產生）",
                        placeholder=f"{st.session_state.user_name}-集合任務-{get_now().strftime('%m%d')}-共{len(filtered_qids)}題",
                        key="combine_task_name"
                    )

                    # ── 預覽 ─────────────────────────────────────────────
                    with st.expander(f"📋 預覽題目清單（{len(filtered_qids)} 題）", expanded=False):
                        st.write(", ".join(sorted(filtered_qids)[:30]) + ("..." if len(filtered_qids) > 30 else ""))

                    # ── 發布 ─────────────────────────────────────────────
                    if st.button("🚀 發布集合任務", type="primary", use_container_width=True, key="combine_publish"):
                        if not target_comb_groups:
                            st.error("❌ 請選擇目標班級")
                        elif not final_comb_stus:
                            st.error("❌ 沒有指派學生")
                        else:
                            _today_str2 = get_now().strftime("%y%m%d")
                            _today_prefix2 = f"T{_today_str2}"
                            _existing2 = [str(r.get('任務編號','') or '') for _, r in df_a.iterrows()] if not df_a.empty else []
                            _today_cnt2 = sum(1 for _e in _existing2 if _e.startswith(_today_prefix2))
                            comb_task_id = f"T{_today_str2}{_today_cnt2+1:03d}"
                            _teacher_name = st.session_state.user_name
                            _publish_time = get_now().strftime("%Y-%m-%d_%H:%M")
                            _groups_label = ','.join(target_comb_groups)
                            _raw_name = comb_task_name.strip() or f"集合任務-{len(filtered_qids)}題-{_groups_label}-{_teacher_name}-{_publish_time}-{comb_date_start}~{comb_date_end}"
                            auto_name = f"[{comb_task_id}] {_raw_name}"
                            new_comb_task = pd.DataFrame([{
                                "建立時間":   get_now().strftime("%Y-%m-%d %H:%M:%S"),
                                "任務名稱":   auto_name,
                                "任務編號":   comb_task_id,
                                "對象班級":   ",".join(target_comb_groups),
                                "指派學生":   ",".join(final_comb_stus),
                                "指派人數":   len(final_comb_stus),
                                "內容":       "",
                                "任務說明":   f"集合自：{', '.join(sel_src_tasks[:3])}{'...' if len(sel_src_tasks)>3 else ''}",
                                "單字設定":   "",
                                "題目數":     len(filtered_qids),
                                "題目ID清單": ",".join(sorted(filtered_qids)),
                                "開始日期":   str(comb_date_start),
                                "結束日期":   str(comb_date_end),
                                "參考學生":   ",".join(ref_stus),
                                "狀態":       "進行中",
                                "類型":       "一般"
                            }])
                            try:
                                _sb_comb = get_supabase()
                                _comb_row = _to_en_assign({
                                    "建立時間":   get_now().strftime("%Y-%m-%d %H:%M:%S"),
                                    "任務名稱":   auto_name,
                                    "任務編號":   comb_task_id,
                                    "對象班級":   ",".join(target_comb_groups),
                                    "指派學生":   ",".join(final_comb_stus),
                                    "指派人數":   len(final_comb_stus),
                                    "內容":       "",
                                    "任務說明":   f"集合自：{', '.join(sel_src_tasks[:3])}{'...' if len(sel_src_tasks)>3 else ''}",
                                    "單字設定":   "",
                                    "題目數":     len(filtered_qids),
                                    "題目ID清單": ",".join(sorted(filtered_qids)),
                                    "開始日期":   str(comb_date_start),
                                    "結束日期":   str(comb_date_end),
                                    "參考學生":   ",".join(ref_stus),
                                    "狀態":       "進行中",
                                    "類型":       "一般"
                                })
                                _sb_comb.table("assignments").insert(_comb_row).execute()
                                load_assignments.clear()
                                st.session_state['_a2_cache_stale'] = True
                                st.session_state['_publish_success'] = f"🎉 集合任務發布成功！\n任務序號：**{comb_task_id}**\n任務名稱：**{auto_name}**\n共 {len(filtered_qids)} 題，已指派給 {len(final_comb_stus)} 位學生。"
                                st.balloons()
                                for _k in ['combine_src_tasks','combine_scope','combine_ref_group',
                                           'combine_date_start','combine_date_end','comb_task_name',
                                           'combine_target_groups','combine_stus']:
                                    st.session_state.pop(_k, None)
                                st.rerun()
                            except Exception as _e_comb:
                                st.error(f"❌ 發布失敗：{_e_comb}")

        # ══════════════════════════════════════════════════════════════════
        # 區塊三：競賽答題模式任務
        # ══════════════════════════════════════════════════════════════════
        st.divider()
        st.subheader("🏆 競賽答題模式")
        st.caption("題目隨機、選項隨機、答完不顯示對錯，最後一起顯示成績和排名")

        with st.expander("➕ 建立競賽任務", expanded=False):
            import re as _re_race

            # 選擇來源任務
            _race_task_opts = ["（請選擇任務）"]
            _df_a_race = pd.DataFrame()
            if not df_a.empty and '任務名稱' in df_a.columns:
                _df_a_race = df_a[df_a.get('狀態', pd.Series(dtype=str)).fillna('') != '已刪除'].copy()
                _df_a_race = _df_a_race[_df_a_race['任務名稱'].str.contains(r'\[T\d+\]', regex=True, na=False)]
                _race_task_opts = ["（請選擇任務）"] + _sort_task_names(_df_a_race['任務名稱'].tolist())

            sel_race_src = st.selectbox("📋 選擇來源任務", _race_task_opts, key="race_src_task")

            # 指派班級
            all_groups_race = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique())
            race_groups = st.multiselect("👥 指派班級", [_group_label(g) for g in all_groups_race], key="race_groups")
            race_group_ids = [g for g in all_groups_race if _group_label(g) in race_groups]

            # 日期
            _rcc1, _rcc2 = st.columns(2)
            race_date_start = _rcc1.date_input("開始日期", value=get_now().date(), key="race_date_start")
            race_date_end   = _rcc2.date_input("結束日期", value=get_now().date(), key="race_date_end")

            if st.button("🚀 發布競賽任務", type="primary", use_container_width=True, key="race_publish"):
                if sel_race_src == "（請選擇任務）":
                    st.error("請先選擇來源任務")
                elif not race_groups:
                    st.error("請選擇指派班級")
                else:
                    _race_row = _df_a_race[_df_a_race['任務名稱'] == sel_race_src].iloc[0]
                    _race_qids_str = str(_race_row.get('題目ID清單','') or '')
                    _race_qids = [q.strip() for q in _race_qids_str.split(',') if q.strip() and q.strip() != 'nan']
                    _race_stus = []
                    for _rg in race_group_ids:
                        _race_stus.extend(df_s[df_s['分組'] == _rg]['姓名'].tolist())
                    _race_stus = sorted(set(_race_stus))

                    try:
                        # 取任務序號
                        _sb_r = get_supabase()
                        _today_r = get_now().strftime("%y%m%d")
                        _exist_r = _sb_r.table("assignments").select("task_id").execute()
                        _today_cnt_r = sum(1 for row in (_exist_r.data or []) if str(row.get('task_id','')).startswith(f'T{_today_r}'))
                        _race_tid = f"T{_today_r}{_today_cnt_r+1:03d}"
                        _groups_lbl = ','.join(race_group_ids)
                        _teacher = st.session_state.user_name
                        _ptime   = get_now().strftime("%Y-%m-%d_%H:%M")
                        _race_name = f"[{_race_tid}] 競賽模式-{_sort_task_names([sel_race_src])[0]}-{len(_race_qids)}題-{_groups_lbl}-{_teacher}-{_ptime}-{race_date_start}~{race_date_end}"

                        _race_payload = _to_en_assign({
                            "建立時間":  get_now().strftime("%Y-%m-%d %H:%M:%S"),
                            "任務名稱":  _race_name,
                            "任務編號":  _race_tid,
                            "對象班級":  _groups_lbl,
                            "指派學生":  ','.join(_race_stus),
                            "指派人數":  len(_race_stus),
                            "內容":      "競賽模式",
                            "任務說明":  f"競賽模式，來源：{sel_race_src}",
                            "單字設定":  "",
                            "題目數":    len(_race_qids),
                            "題目ID清單": ','.join(_race_qids),
                            "開始日期":  str(race_date_start),
                            "結束日期":  str(race_date_end),
                            "參考學生":  '',
                            "狀態":      "進行中",
                            "類型":      "競賽",
                        })
                        _sb_r.table("assignments").insert(_race_payload).execute()
                        load_assignments.clear()
                        st.session_state['_a2_cache_stale'] = True
                        st.success(f"🎉 競賽任務發布！序號：{_race_tid}，共 {len(_race_qids)} 題，{len(_race_stus)} 位學生")
                        st.balloons()
                        st.rerun()
                    except Exception as _e_race:
                        st.error(f"❌ 發布失敗：{_e_race}")

        # ══════════════════════════════════════════════════════════════════
        # 區塊四：任務列表
        # ══════════════════════════════════════════════════════════════════
        st.divider()
        st.subheader("📋 任務列表")

        # ── 任務列表（處理結果快取在 session_state，避免每次 rerun 重跑）──
        _a2_cache_key = f"_df_a2_processed_{len(df_a)}_{id(df_a)}"
        if _a2_cache_key not in st.session_state or st.session_state.get('_a2_cache_stale', False):
            df_a2 = df_a[df_a.get('狀態', pd.Series(dtype=str)).fillna('') != '已刪除'].copy() if not df_a.empty else pd.DataFrame()
            if not df_a2.empty and '建立時間' in df_a2.columns:
                df_a2 = df_a2.sort_values(
                    by='任務名稱',
                    key=lambda col: col.apply(lambda n: re.sub(r'^\[T\d+\]\s*', '', str(n)).strip().lower()),
                    ascending=True
                ).reset_index(drop=True)
            if not df_a2.empty and '任務名稱' in df_a2.columns:
                df_a2 = df_a2[df_a2['任務名稱'].str.contains(r'\[T\d+\]', regex=True, na=False)]
            # 提取老師名
            def _get_teacher(name):
                clean = re.sub(r'^\[T\d+\]\s*', '', str(name).strip())
                m = re.search(r'(\d{4}-\d{2}-\d{2}_\d{2}:\d{2})', clean)
                if m:
                    before_dt = clean[:m.start()].rstrip('-')
                    parts = before_dt.split('-')
                    if parts:
                        return parts[-1].strip()
                return clean.split('-')[0].strip() or '未知'
            if not df_a2.empty:
                df_a2['_teacher'] = df_a2['任務名稱'].apply(_get_teacher)
            for _k_old in [k for k in list(st.session_state.keys()) if str(k).startswith('_df_a2_processed_')]:
                st.session_state.pop(_k_old, None)  # V2.9.613：舊的先清掉（id 每次重跑都不同，原本會越存越多份）
            st.session_state[_a2_cache_key] = df_a2
            st.session_state['_a2_cache_stale'] = False
        else:
            df_a2 = st.session_state[_a2_cache_key]

        # ── V2.9.593：對話練習的指派（另一張表 dialog_assignments）也列進任務列表 ──
        _tl_dlg_err = ""
        if dlgp is not None:
            try:
                _dlg_rows, _tl_dlg_err = dlgp._load_assignments(get_supabase, dlgp._assign_ver())
            except Exception as _e_tld:
                _dlg_rows, _tl_dlg_err = [], f"{type(_e_tld).__name__}: {_e_tld}"
            if _dlg_rows:
                _stu_grp = {}
                if df_s is not None and not df_s.empty and '姓名' in df_s.columns and '分組' in df_s.columns:
                    _stu_grp = dict(zip(df_s['姓名'].astype(str).str.strip(), df_s['分組'].astype(str).str.strip()))
                _drs = []
                for _a in _dlg_rows:
                    _stus = [x.strip() for x in str(_a.get('students') or '').split(',') if x.strip()]
                    _grps = sorted({_stu_grp.get(x, '') for x in _stus} - {'', 'nan'})
                    _ttl = re.sub(r'^🗣️\s*', '', str(_a.get('title') or '')).strip() or str(_a.get('dialog_id') or '')
                    _drs.append({
                        '任務名稱': f"[D{_a.get('id')}] 🗣️ 對話練習-{_ttl}",
                        '對象班級': '、'.join(_grps), '指派學生': ','.join(_stus),
                        '開始日期': str(_a.get('created_at') or '')[:10], '結束日期': str(_a.get('end_date') or '')[:10],
                        '狀態': str(_a.get('status') or '進行中'), '建立時間': f"DLG:{_a.get('id')}",
                        '任務編號': f"D{_a.get('id')}", '題目ID清單': '',
                        '任務說明': f"🗣️ 對話 {_a.get('dialog_id') or ''}｜{_a.get('rounds') or ''} 輪｜關卡：{_a.get('stages') or ''}",
                        '_teacher': str(_a.get('created_by') or '').strip() or '未知',
                        '_dlg': str(_a.get('id')), '_dlg_dialog': str(_a.get('dialog_id') or ''),
                        '_dlg_rounds': str(_a.get('rounds') or ''),
                    })
                _base = (int(max(df_a2.index)) + 1) if not df_a2.empty else 0
                _ddf = pd.DataFrame(_drs, index=range(_base, _base + len(_drs)))
                df_a2 = pd.concat([df_a2, _ddf]) if not df_a2.empty else _ddf
                df_a2 = df_a2.sort_values(
                    by='任務名稱', kind='stable',
                    key=lambda col: col.apply(lambda n: re.sub(r'^\[[TD]\d+\]\s*', '', str(n)).strip().lower()))
        if _tl_dlg_err:
            st.caption(f"⚠️ 對話練習的指派讀取失敗：{_tl_dlg_err}")

        # ── V2.9.579：任務列表搜尋（關鍵字＋條件篩選）──────────────────────
        def _tl_type(name):
            """任務名稱「[T12] 單選-…」→ 題型「單選」"""
            return re.sub(r'^\[[TD]\d+\]\s*', '', str(name)).split('-')[0].strip() or '其他'

        def _tl_groups(v):
            return [g.strip() for g in re.split(r'[,，、]', str(v or '')) if g.strip() and g.strip() != 'nan']

        def _filter_task_list(df, kw, groups, types, status, period, today):
            if df.empty:
                return df
            m = pd.Series(True, index=df.index)
            if kw.strip():
                hay = pd.Series('', index=df.index)
                for _c in ['任務名稱', '對象班級', '指派學生', '任務說明', '任務編號']:
                    if _c in df.columns:
                        hay = hay + ' ' + df[_c].fillna('').astype(str)
                hay = hay.str.lower()
                for _w in kw.lower().split():   # 空白分開的每個字都要出現
                    m &= hay.str.contains(_w, regex=False)
            if groups and '對象班級' in df.columns:
                _gs = set(groups)
                m &= df['對象班級'].apply(lambda v: bool(_gs & set(_tl_groups(v))))
            if types:
                m &= df['任務名稱'].apply(_tl_type).isin(types)
            if status != '全部' and '狀態' in df.columns:
                _stt = df['狀態'].fillna('').astype(str).replace('', '進行中')
                m &= (_stt == status)
            if period != '全部':
                _s = pd.to_datetime(df.get('開始日期', pd.Series('', index=df.index)), errors='coerce').dt.date
                _e = pd.to_datetime(df.get('結束日期', pd.Series('', index=df.index)), errors='coerce').dt.date
                if period == '期間內（今天）':
                    m &= (_s.isna() | (_s <= today)) & (_e.isna() | (_e >= today))
                elif period == '已過結束日':
                    m &= _e.notna() & (_e < today)
                elif period == '還沒開始':
                    m &= _s.notna() & (_s > today)
            return df[m]

        def _tl_delete_tasks(created_list):
            """V2.9.582：把任務標記為「已刪除」（和展開後的「🗑️ 刪除此任務」相同做法），完成後重新整理任務列表"""
            _ok, _err = 0, []
            sb = get_supabase()
            _dlg_del = False
            for _ct in [str(c) for c in created_list if str(c or '').strip() and str(c) != 'nan']:
                try:
                    if _ct.startswith("DLG:"):   # V2.9.593：對話練習的指派
                        sb.table("dialog_assignments").update({"status": "已刪除"}).eq("id", int(_ct[4:])).execute()
                        _dlg_del = True
                    else:
                        sb.table("assignments").update({"status": "已刪除"}).eq("created_at", _ct).execute()
                    _ok += 1
                except Exception as e:
                    _err.append(f"{_ct}：{e}")
            if _dlg_del and dlgp is not None:
                try:
                    dlgp._load_assignments.clear()
                    dlgp._bump_assign()
                except Exception:
                    pass
            load_assignments.clear()
            st.session_state['_a2_cache_stale'] = True
            st.session_state.pop('_tl_qdel', None)
            st.session_state.pop('_tl_bulk', None)
            st.session_state['_tl_del_msg'] = (f"✅ 已刪除 {_ok} 個任務" + (f"；{len(_err)} 個失敗：" + "；".join(_err[:3]) if _err else ""))
            st.rerun()

        if st.session_state.get('_tl_del_msg'):
            st.success(st.session_state.pop('_tl_del_msg'))

        # V2.9.581：題目範圍（同「單選題範圍」）：版本／單元／年度／冊編號／課編號／學校／卷別
        _TL_DIMS = ['版本', '單元', '年度', '冊編號', '課編號', '學校', '卷別']

        def _tl_num_key(x):
            s = str(x)
            return (0, float(s), '') if re.fullmatch(r'\d+(\.\d+)?', s) else (1, 0.0, s)

        def _tl_scope_map(df):
            """每個任務的題目範圍：從「題目ID清單」解析版本／年度／冊／單元／課；學校／卷別查題庫"""
            try:   # 任務內容沒變就沿用上次算好的（不用 id(df_a)，每次重跑都會變）
                sk = '_tl_scope_' + str(len(df)) + '_' + str(int(pd.util.hash_pandas_object(
                    df.get('題目ID清單', pd.Series('', index=df.index)).astype(str), index=True).sum()))
            except Exception:
                sk = '_tl_scope_' + _a2_cache_key
            if sk in st.session_state:
                return st.session_state[sk]
            for _k in [k for k in st.session_state.keys() if str(k).startswith('_tl_scope_')]:
                del st.session_state[_k]
            sp = {}
            _need = ['版本', '年度', '冊編號', '單元', '課編號', '句編號']
            for _bank, _pfx in ((df_mcq, ''), (df_q, ''), (df_rm, 'RM_'), (df_r, 'R_'), (df_v, 'V_')):
                if _bank is None or _bank.empty or not ({'學校', '卷別'} & set(_bank.columns)) \
                        or not all(c in _bank.columns for c in _need):
                    continue
                _ids = _pfx + _bank['版本'].astype(str)
                for c in _need[1:]:
                    _ids = _ids + '_' + _bank[c].astype(str)
                _sch = _bank['學校'].astype(str) if '學校' in _bank.columns else pd.Series('', index=_bank.index)
                _pap = _bank['卷別'].astype(str) if '卷別' in _bank.columns else pd.Series('', index=_bank.index)
                for _i, _s, _p in zip(_ids, _sch, _pap):
                    _s, _p = _s.strip(), _p.strip()
                    if (_s and _s != 'nan') or (_p and _p != 'nan'):
                        sp[_i] = (_s if _s != 'nan' else '', _p if _p != 'nan' else '')
            out = {}
            for _ix, _ids_str in df.get('題目ID清單', pd.Series('', index=df.index)).items():
                d = {k: set() for k in _TL_DIMS}
                for q in str(_ids_str or '').split(','):
                    q = q.strip()
                    if not q or q == 'nan':
                        continue
                    parts = q.split('_')
                    if parts[0] == 'LP':
                        continue
                    if parts[0] in ('V', 'R', 'RM', 'LS'):
                        parts = parts[1:]
                    if len(parts) < 6:
                        continue
                    d['版本'].add('_'.join(parts[:-5])); d['年度'].add(parts[-5]); d['冊編號'].add(parts[-4])
                    d['單元'].add(parts[-3]); d['課編號'].add(parts[-2])
                    _sp = sp.get(q)
                    if _sp:
                        if _sp[0]: d['學校'].add(_sp[0])
                        if _sp[1]: d['卷別'].add(_sp[1])
                out[_ix] = d
            st.session_state[sk] = out
            return out

        _tl_m = None
        _tl_scope_sel = ()
        if not df_a2.empty and '任務名稱' in df_a2.columns:
            _tl_scope = _tl_scope_map(df_a2)
            _tl_open = any(st.session_state.get(k) for k in ['tl_kw', 'tl_groups', 'tl_types'] + [f'tl_s_{j}' for j in range(len(_TL_DIMS))])
            with st.expander("🔍 搜尋任務", expanded=_tl_open):
                _tl_c1, _tl_c2 = st.columns([3, 1])
                _tl_kw = _tl_c1.text_input("關鍵字（任務名稱、班級、學生、說明；空白分開＝全部都要符合）",
                                           key="tl_kw", placeholder="例如：單選 801 王小明")
                _tl_c2.write("")

                def _tl_reset():   # 用 callback 把每個欄位設回預設值（只 pop 的話，畫面上的字會殘留）
                    st.session_state.update({'tl_kw': '', 'tl_groups': [], 'tl_types': [],
                                             'tl_status': '全部', 'tl_period': '全部',
                                             **{f'tl_s_{j}': [] for j in range(len(_TL_DIMS))}})
                _tl_c2.button("✖ 清除條件", key="tl_clear", use_container_width=True, on_click=_tl_reset)

                st.markdown("**⚙️ 題目範圍**（空白 = 全部）")
                _tl_sc = st.columns(5)
                _tl_m = pd.Series(True, index=df_a2.index)
                _tl_ixs = df_a2.index.to_series()
                for _j, _dim in enumerate(_TL_DIMS):
                    _opts = sorted({v for ix in df_a2.index[_tl_m] for v in _tl_scope.get(ix, {}).get(_dim, ())}, key=_tl_num_key)
                    _key = f'tl_s_{_j}'
                    if st.session_state.get(_key):   # 上一層改了 → 不在選項裡的選擇拿掉
                        st.session_state[_key] = [v for v in st.session_state[_key] if v in _opts]
                    if _dim in ('學校', '卷別'):
                        if not _opts:
                            continue
                        _sel = st.multiselect(("🏫 學校" if _dim == '學校' else "📄 卷別") + "（可複選，空白 = 全部）", _opts, key=_key)
                    else:
                        _sel = _tl_sc[_j].multiselect(_dim, _opts, key=_key)
                    if _sel:
                        _ss = set(_sel)
                        _tl_m &= _tl_ixs.map(lambda ix, _d=_dim, _s=_ss: bool(_s & _tl_scope.get(ix, {}).get(_d, set())))
                        _tl_scope_sel += ((_dim, tuple(_sel)),)

                _tl_c3, _tl_c4, _tl_c5, _tl_c6 = st.columns(4)
                _tl_gopts = sorted({g for v in df_a2.get('對象班級', pd.Series(dtype=str)) for g in _tl_groups(v)})
                _tl_groups_sel = _tl_c3.multiselect("👥 班級", _tl_gopts, key="tl_groups",
                                                    format_func=lambda g: _group_label(g))
                _tl_topts = sorted(set(df_a2['任務名稱'].apply(_tl_type)), key=lambda x: (x != '🗣️ 對話練習', x))   # V2.9.596 對話練習排第一
                _tl_types_sel = _tl_c4.multiselect("📝 題型", _tl_topts, key="tl_types")
                _tl_sopts = ['全部'] + sorted(set(df_a2.get('狀態', pd.Series(dtype=str)).fillna('').astype(str).replace('', '進行中')))
                _tl_status = _tl_c5.selectbox("📌 狀態", _tl_sopts, key="tl_status")
                _tl_period = _tl_c6.selectbox("📅 日期", ['全部', '期間內（今天）', '已過結束日', '還沒開始'], key="tl_period")
            _tl_n0 = len(df_a2)
            if _tl_m is not None:
                df_a2 = df_a2[_tl_m]
            df_a2 = _filter_task_list(df_a2, _tl_kw, _tl_groups_sel, _tl_types_sel, _tl_status, _tl_period, get_now().date())
            _tl_sig = (_tl_kw, tuple(_tl_groups_sel), tuple(_tl_types_sel), _tl_status, _tl_period, _tl_scope_sel)
            if st.session_state.get('_tl_sig') != _tl_sig:   # 條件變了 → 每位老師的分頁回到第 1 頁
                st.session_state['_tl_sig'] = _tl_sig
                for _k in [k for k in st.session_state.keys() if str(k).startswith('task_page_')]:
                    st.session_state[_k] = 0
            if len(df_a2) != _tl_n0:
                st.caption(f"🔍 符合條件：{len(df_a2)} / {_tl_n0} 個任務")
                # V2.9.582：一次刪除篩選出來的全部任務（要再按一次確認）
                if not df_a2.empty:
                    _bd_sig = repr(_tl_sig)
                    if st.session_state.get('_tl_bulk') != _bd_sig:
                        if st.button(f"🗑️ 刪除這 {len(df_a2)} 個篩選出來的任務", key="tl_bulk_del"):
                            st.session_state['_tl_bulk'] = _bd_sig
                            st.rerun()
                    else:
                        st.warning(f"⚠️ 確定要刪除符合條件的 {len(df_a2)} 個任務？（包含其他老師分頁裡的任務）")
                        _bc1, _bc2 = st.columns(2)
                        if _bc1.button(f"✅ 確定刪除 {len(df_a2)} 個任務", key="tl_bulk_ok", type="primary", use_container_width=True):
                            _tl_delete_tasks(df_a2.get('建立時間', pd.Series(dtype=str)).tolist())
                        if _bc2.button("取消", key="tl_bulk_no", use_container_width=True):
                            st.session_state.pop('_tl_bulk', None)
                            st.rerun()
            if df_a2.empty:
                st.info("沒有符合搜尋條件的任務。")

        if df_a2.empty or '任務名稱' not in df_a2.columns:
            if _a2_cache_key in st.session_state and st.session_state[_a2_cache_key].empty:
                st.info("目前尚無任務。")
        else:
            teachers = sorted(df_a2['_teacher'].unique().tolist()) if '_teacher' in df_a2.columns else []

            # 依老師建立 Tab，登入老師排第一
            current_teacher = st.session_state.get('user_name', '')
            if current_teacher in teachers:
                teachers = [current_teacher] + [t for t in teachers if t != current_teacher]

            if len(teachers) == 1:
                teacher_map  = {teachers[0]: st.container()}
            else:
                # V2.9.589：st.tabs 在重新整理後會跳回第一個分頁 → 改用會記住的選擇鈕，只畫選到的老師
                if st.session_state.get('tl_teacher') not in teachers:
                    st.session_state['tl_teacher'] = teachers[0]
                _tl_t = st.radio("👩‍🏫 老師", teachers, key="tl_teacher", horizontal=True, label_visibility="collapsed")
                teacher_map  = {_tl_t: st.container()}

            for teacher, tab_container in teacher_map.items():
                with tab_container:
                    df_teacher = df_a2[df_a2['_teacher'] == teacher]
                    # V2.9.631：先列出題型分類（預設收合），點分類才畫裡面的任務；搜尋時自動展開
                    TASK_PAGE = 50

                    def _tl_toggle(k, v):
                        st.session_state[k] = v

                    def _tl_rows(df):
                        """依分類畫標題列，展開的分類才逐一交出 (idx, row)"""
                        _filt = len(df_a2) != _tl_n0
                        _tts  = df['類型'].tolist() if '類型' in df.columns else [''] * len(df)
                        _cats = {}
                        for _p, (_nm, _tt) in enumerate(zip(df['任務名稱'].tolist(), _tts)):
                            if re.match(r'^\[D\d+\]', str(_nm)):   # 對話練習排第一
                                _cats.setdefault(-1, []).append((_task_nat(_nm), _p))
                            else:
                                _sk = _task_sort_key(_nm, _tt)
                                _cats.setdefault(_sk[0], []).append((_sk, _p))
                        for _c in sorted(_cats):
                            _pos  = [p for _, p in sorted(_cats[_c])]
                            _head = "🗣️ 對話練習" if _c < 0 else _TASK_HEADS[_c]
                            _ck   = f"_tl_cat_{teacher}_{_c}" + ("_f" if _filt else "")
                            _copen = st.session_state.get(_ck, _filt)
                            st.button(f"{'▼' if _copen else '▶'}　{_head}　（{len(_pos)} 個任務）", key=f"btn{_ck}",
                                      use_container_width=True, type="primary" if _copen else "secondary",
                                      on_click=_tl_toggle, args=(_ck, not _copen))
                            if not _copen:
                                continue
                            _pages = max(1, (len(_pos) + TASK_PAGE - 1) // TASK_PAGE)
                            _pk    = f"task_page_{teacher}_{_c}"
                            _pg    = min(st.session_state.get(_pk, 0), _pages - 1)
                            if _pages > 1:
                                tp1, tp2, tp3 = st.columns([1, 3, 1])
                                tp1.button("◀", key=f"tp_prev_{teacher}_{_c}", disabled=_pg == 0, on_click=_tl_toggle, args=(_pk, _pg - 1))
                                tp2.caption(f"第 {_pg+1}/{_pages} 頁（共 {len(_pos)} 個任務）")
                                tp3.button("▶", key=f"tp_next_{teacher}_{_c}", disabled=_pg >= _pages - 1, on_click=_tl_toggle, args=(_pk, _pg + 1))
                            yield from df.iloc[_pos[_pg * TASK_PAGE:(_pg + 1) * TASK_PAGE]].iterrows()

                    for idx, row in _tl_rows(df_teacher):
                        task_name    = row.get('任務名稱', '未命名')
                        task_group   = row.get('對象班級', row.get('對象', ''))
                        task_start   = row.get('開始日期', '')
                        task_end     = row.get('結束日期', '')
                        task_status  = str(row.get('狀態', '進行中'))
                        date_info    = f"{task_start} ～ {task_end}" if task_start else ""
                        done_icon    = "⚫" if task_status == '已結束' else "🔵"
                        _exp_key     = f"exp_{teacher}_{idx}"

                        # 標題列：任務名稱 + 展開/收起按鈕
                        _col1, _col2, _col3 = st.columns([8, 1, 1])
                        _col1.markdown(f"**{done_icon} {task_name}**　{task_group}　{date_info}")
                        _is_open = st.session_state.get(_exp_key, False)
                        if _col2.button("▼" if not _is_open else "▲", key=f"btn_{_exp_key}", use_container_width=True):
                            st.session_state[_exp_key] = not _is_open
                            st.rerun()
                        # V2.9.582：不用展開就能刪除（按 🗑️ 後要再按一次「確定刪除」）
                        _qd_key = str(row.get('建立時間', '')) or f"{teacher}_{idx}"
                        if _col3.button("🗑️", key=f"qdel_{_exp_key}", use_container_width=True, help="刪除這個任務"):
                            st.session_state['_tl_qdel'] = _qd_key
                            st.rerun()
                        if st.session_state.get('_tl_qdel') == _qd_key:
                            _qc1, _qc2, _qc3 = st.columns([6, 2, 2])
                            _qc1.warning(f"確定要刪除「{task_name}」？")
                            if _qc2.button("✅ 確定刪除", key=f"qdel_ok_{_exp_key}", type="primary", use_container_width=True):
                                _tl_delete_tasks([row.get('建立時間', '')])
                            if _qc3.button("取消", key=f"qdel_no_{_exp_key}", use_container_width=True):
                                st.session_state.pop('_tl_qdel', None)
                                st.rerun()

                        _dlg_id = str(row.get('_dlg', '') or '')
                        if _dlg_id and _dlg_id != 'nan':   # V2.9.593：對話練習
                            if _is_open:
                                st.info(str(row.get('任務說明', '')))
                                _d_stus = [x for x in str(row.get('指派學生', '')).split(',') if x.strip()]
                                _d_logs = []
                                try:
                                    _d_logs = dlgp._load_dlg_logs(get_supabase, int(_dlg_id), dlgp._assign_ver()) if dlgp is not None else []
                                except Exception as _e_dl:
                                    st.caption(f"⚠️ 練習紀錄讀取失敗：{_e_dl}")
                                _d_cnt, _d_rnd = {}, {}
                                for _lg in _d_logs or []:
                                    _nm = str(_lg.get('name') or '').strip()
                                    _d_cnt[_nm] = _d_cnt.get(_nm, 0) + 1
                                    try:
                                        _d_rnd.setdefault(_nm, set()).add((str(_lg.get('stage') or ''), int(_lg.get('round_no') or 0)))
                                    except Exception:
                                        pass
                                _dm1, _dm2, _dm3 = st.columns(3)
                                _dm1.metric("指派人數", len(_d_stus))
                                _dm2.metric("有練習的人", sum(1 for x in _d_stus if _d_cnt.get(x)))
                                _dm3.metric("每關輪數", str(row.get('_dlg_rounds', '')))
                                if _d_stus:
                                    st.markdown("**學生練習狀況：**")
                                    _dsc = st.columns(min(len(_d_stus), 5))
                                    for _i, _nm in enumerate(_d_stus):
                                        _n = _d_cnt.get(_nm, 0)
                                        _dsc[_i % 5].markdown(f"{'🔄' if _n else '⬜'} **{_nm}**  \n"
                                                              + (f"{_n} 句・{len(_d_rnd.get(_nm, ()))} 輪" if _n else "還沒練"))
                                st.caption("錄音和每句的自評，請到「🗣️ 對話練習 → 學生紀錄」查看；要改內容請刪除後重新指派。")
                            continue

                        if _is_open:
                            # ── 展開後才計算 ─────────────────────────────────
                            task_stu_str = str(row.get('指派學生', ''))
                            task_q_ids   = str(row.get('題目ID清單', ''))
                            assigned_stus = [s.strip() for s in task_stu_str.split(',') if s.strip()] if task_stu_str else []
                            q_ids_set     = set([q.strip() for q in task_q_ids.split(',') if q.strip()]) if task_q_ids else set()
                            task_q_count  = len(q_ids_set) if q_ids_set else max(int(float(str(row.get('題目數', 0)) or 0)), 0)
                            assign_count  = len(assigned_stus)

                            # 取任務編號（用來篩選 logs）
                            _tid = str(row.get('任務編號', '') or '')
                            if not _tid:
                                _m = re.search(r'\[T(\d+)\]', task_name)
                                if _m: _tid = 'T' + _m.group(1)

                            # 依任務編號篩選 df_l
                            if _tid and not df_l.empty and '任務名稱' in df_l.columns:
                                df_l_task = df_l[df_l['任務名稱'].fillna('') == _tid]
                                if df_l_task.empty:
                                    df_l_task = df_l
                            else:
                                df_l_task = df_l

                            # 計算完成人數
                            completed = 0
                            if assigned_stus and q_ids_set and not df_l_task.empty and '題目ID' in df_l_task.columns:
                                for stu in assigned_stus:
                                    stu_done = set(df_l_task[(df_l_task['姓名'] == stu) & (~df_l_task['結果'].str.contains('📖', na=False))]['題目ID'].tolist())
                                    if q_ids_set.issubset(stu_done):
                                        completed += 1

                            all_done = (completed == assign_count and assign_count > 0)
                            # 任務說明
                            admin_desc = str(row.get('任務說明', '')).strip()
                            if admin_desc and admin_desc != 'nan':
                                st.info(f"📋 {admin_desc}")
        
                            ic1, ic2, ic3, ic4 = st.columns(4)
                            ic1.metric("指派人數", assign_count)
                            ic2.metric("已完成", completed)
                            ic3.metric("題目數", task_q_count)
                            ic4.metric("狀態", "🟢 全部完成" if all_done else ("🔴 進行中" if task_status != '已結束' else "⚫ 已結束"))
        
                            # 各學生完成狀況
                            if assigned_stus and q_ids_set and not df_l_task.empty and '題目ID' in df_l_task.columns:
                                st.markdown("**學生完成狀況：**")
                                sc = st.columns(min(len(assigned_stus), 5))
                                for i, stu in enumerate(assigned_stus):
                                    stu_done = set(df_l_task[(df_l_task['姓名'] == stu) & (~df_l_task['結果'].str.contains('📖', na=False))]['題目ID'].tolist())
                                    done_q   = len(q_ids_set & stu_done)
                                    sc[i % 5].markdown(f"{'✅' if q_ids_set.issubset(stu_done) else '🔄'} **{stu}**  \n{done_q}/{task_q_count} 題")
        
                            st.divider()
                            st.markdown("**✏️ 修改任務內容**")

                            # 日期
                            ed1, ed2 = st.columns(2)
                            try:
                                cur_start = datetime.strptime(task_start, "%Y-%m-%d").date() if task_start else get_now().date()
                                cur_end   = datetime.strptime(task_end,   "%Y-%m-%d").date() if task_end   else get_now().date() + timedelta(days=7)
                            except:
                                cur_start = get_now().date()
                                cur_end   = get_now().date() + timedelta(days=7)
                            new_start = ed1.date_input("開始日期", value=cur_start, key=f"edit_start_{idx}")
                            new_end   = ed2.date_input("結束日期", value=cur_end,   key=f"edit_end_{idx}")

                            # 任務名稱：自動把結尾日期~日期換成新的
                            import re as _re3
                            def _update_name_dates(name, s, e):
                                new = _re3.sub(r'\d{4}-\d{2}-\d{2}~\d{4}-\d{2}-\d{2}$', f"{s}~{e}", str(name).strip())
                                return new
                            auto_new_name = _update_name_dates(task_name, new_start, new_end)
                            # key 用 idx + 建立時間 hash，確保每個任務獨立
                            _name_key = f"edit_name_{idx}_{str(row.get('建立時間',''))}"
                            # 初始化時才寫入，避免被其他任務覆蓋
                            if _name_key not in st.session_state:
                                st.session_state[_name_key] = auto_new_name
                            new_name = st.text_input("任務名稱（可手動修改）", key=_name_key)
        
                            # 學生（可刪除）
                            st.markdown("**👥 指派學生（取消勾選即移除）**")
                            all_stu_pool = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['姓名'].tolist())
                            new_stus = st.multiselect(
                                "學生名單", all_stu_pool,
                                default=[s for s in assigned_stus if s in all_stu_pool],
                                key=f"edit_stus_{idx}"
                            )
        
                            if st.button("💾 儲存修改", key=f"save_task_{idx}", type="primary", use_container_width=True):
                                if new_end < new_start:
                                    st.error("❌ 結束日期不能早於開始日期")
                                elif not new_stus:
                                    st.error("❌ 請至少保留一位學生")
                                else:
                                    try:
                                        sb = get_supabase()
                                        task_created = str(row.get('建立時間', ''))
                                        sb.table("assignments").update({
                                            "task_name":         new_name.strip(),
                                            "start_date":        str(new_start),
                                            "end_date":          str(new_end),
                                            "assigned_students": ",".join(new_stus),
                                            "student_count":     str(len(new_stus))
                                        }).eq("created_at", task_created).execute()
                                        st.success("✅ 任務已更新")
                                        st.rerun()
                                    except Exception as e:
                                        st.error(f"儲存失敗：{e}")
        
                            st.divider()
                            del_key = f"del_task_{idx}"
                            if st.button("🗑️ 刪除此任務", key=del_key):
                                try:
                                    sb = get_supabase()
                                    task_created = str(row.get('建立時間', ''))
                                    sb.table("assignments").update({
                                        "status": "已刪除"
                                    }).eq("created_at", task_created).execute()
                                    st.success("✅ 任務已標記刪除")
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"刪除失敗：{e}")
        
                            # ── V2.9.584：題目列表＋勾選產生翻譯解析頁 ─────────────
                            if task_q_ids and task_q_ids != 'nan':
                                try:
                                    _tq_frag(task_q_ids, key=f"{idx}", title=re.sub(r'^\[T\d+\]\s*', '', str(task_name)))
                                except Exception as _tq_e:
                                    if type(_tq_e).__name__ in ("StopException", "RerunException", "RerunData"):
                                        raise
                                    st.warning(f"題目列表顯示失敗：{type(_tq_e).__name__}: {_tq_e}")

                            # ── 下載 PDF（功能5）─────────────────────────────
                            if q_ids_set:
                                st.divider()
                                st.markdown("**🖨️ 下載 PDF**")
        
                                def _get_task_questions(qids):
                                    df_q, df_s, df_mcq = _core_for_ids(qids)  # V2.9.615：不再每次開始任務都重新下載整個題庫
                                    df_q2 = pd.concat([df_q, df_mcq.assign(_type='mcq')], ignore_index=True) if not df_mcq.empty else df_q.copy()
                                    df_q2['題目ID'] = _rowmap(df_q2, lambda r: f"{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                                    df_q2 = df_q2.drop_duplicates(subset='題目ID', keep='last')
                                    df_q2['題目ID'] = _rowmap(df_q2, lambda r: f"{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                                    norm_ids = set(qid[2:] if qid.startswith('V_') else qid for qid in qids)
                                    return df_q2[df_q2['題目ID'].isin(norm_ids)].to_dict('records')
        
                                task_q_list = _get_task_questions(q_ids_set)
                                if task_q_list:
                                    export_mode_t1 = st.radio(
                                        "列印內容",
                                        ["① 只有題目", "② 題目＋答案＋解析"],
                                        horizontal=True, key=f"export_mode_task_{idx}"
                                    )
                                    t1_mode_num = 1 if "①" in export_mode_t1 else 2
                                    title_tsk   = f"{task_name}-共{len(task_q_list)}題"
        
                                    # 當選項改變時重新產生
                                    pdf_cache_key_t = f"pdf_task_{idx}_{t1_mode_num}"
                                    if st.session_state.get(f'pdf_task_cache_{idx}') != pdf_cache_key_t:
                                        try:
                                            pdf_task = _gen_print_pdf(task_q_list, t1_mode_num, title=title_tsk)
                                            st.session_state[f'pdf_task_data_{idx}']  = pdf_task
                                            st.session_state[f'pdf_task_name_{idx}']  = f"{title_tsk}.pdf"
                                            st.session_state[f'pdf_task_cache_{idx}'] = pdf_cache_key_t
                                            st.session_state[f'pdf_task_cnt_{idx}']   = 0
                                        except Exception as e:
                                            st.error(f"❌ PDF 產生失敗：{e}")
        
                                    if st.session_state.get(f'pdf_task_data_{idx}'):
                                        cnt_t = st.session_state.get(f'pdf_task_cnt_{idx}', 0)
                                        tl1, tl2 = st.columns(2)
                                        tl1.download_button(
                                            label=f"⬇️ 下載 PDF（{export_mode_t1[:1]}）",
                                            data=bytes(st.session_state[f'pdf_task_data_{idx}']),
                                            file_name=st.session_state.get(f'pdf_task_name_{idx}', 'print.pdf'),
                                            mime="application/pdf",
                                            use_container_width=True,
                                            key=f"dl_pdf_task_{idx}_{cnt_t}",
                                            on_click=lambda i=idx, c=cnt_t: st.session_state.update({f'pdf_task_cnt_{i}': c + 1})
                                        )
                                        tl2.download_button(
                                            label="📊 下載 CSV",
                                            data=_gen_csv(task_q_list, t1_mode_num),
                                            file_name=f"{title_tsk}.csv",
                                            mime="text/csv",
                                            use_container_width=True,
                                            key=f"dl_csv_task_{idx}_{cnt_t}"
                                        )

    with t2:
        st.subheader("👥 學生帳號清單")

        # ── 同步到 Supabase ──────────────────────────────────────────────
        _sync_c1, _sync_c2 = st.columns([4, 1])
        _sync_c1.caption("將 Google Sheets 學生資料同步到 Supabase students 資料表（自動建表）")
        if _sync_c2.button("🔄 同步到 Supabase", key="sync_students_to_sb", use_container_width=True):
            try:
                _sb_sync = get_supabase()
                # 讀取最新的 students 工作表
                _df_sync = conn.read(worksheet="students", ttl=0).fillna("").astype(str).replace(r'\.0$', '', regex=True)
                _df_sync = _df_sync[[c for c in _df_sync.columns if not str(c).startswith('Unnamed')]]

                # 自動建立資料表（若不存在）
                _create_sql = """
                CREATE TABLE IF NOT EXISTS students (
                    id bigserial primary key,
                    account text,
                    password text,
                    name text unique not null,
                    group_id text,
                    school_year text,
                    version text,
                    updated_at timestamptz default now()
                );
                """
                try:
                    _sb_sync.rpc('execute_sql', {'sql': _create_sql}).execute()
                except:
                    pass  # 若 rpc 不存在，嘗試直接 upsert（資料表已存在）

                # 欄位對照（中文→英文）
                _col_map = {
                    '帳號': 'account',
                    '密碼': 'password',
                    '姓名': 'name',
                    '分組': 'group_id',
                    '學年': 'school_year',
                    '版本': 'version',
                }
                _rows = []
                for _, r in _df_sync.iterrows():
                    _row = {}
                    for cn, en in _col_map.items():
                        _val = str(r.get(cn, '') or '').strip()
                        # 帳號和密碼：確保4位數字字串（補0）
                        if en in ('account', 'password') and _val.isdigit():
                            _val = _val.zfill(4)
                        _row[en] = _val
                    if _row.get('name'):  # 跳過空白列
                        _rows.append(_row)

                # 依姓名去重（保留最後一筆），避免同批 upsert 出現重複 name 衝突
                _name_seen = {}
                for _r in _rows:
                    _name_seen[_r['name']] = _r  # 後面的覆蓋前面的
                _dup_names = [n for n in set(r['name'] for r in _rows) if sum(1 for r in _rows if r['name'] == n) > 1]
                _rows = list(_name_seen.values())
                if _dup_names:
                    st.warning(f"⚠️ Google Sheet 中發現重複姓名（已自動取最後一筆）：{', '.join(_dup_names)}")

                if _rows:
                    with st.spinner(f"⏳ 同步 {len(_rows)} 筆學生資料..."):
                        # 刪除已不在 Google Sheets 的學生
                        _names_in_sheet = [r['name'] for r in _rows]
                        # 取得 Supabase 現有學生
                        _existing = _sb_sync.table("students").select("name").execute()
                        _existing_names = [r['name'] for r in (_existing.data or [])]
                        _to_delete = [n for n in _existing_names if n not in _names_in_sheet]
                        if _to_delete:
                            for _dn in _to_delete:
                                _sb_sync.table("students").delete().eq("name", _dn).execute()
                        # upsert 新增/更新
                        _batch_size = 100
                        for _i in range(0, len(_rows), _batch_size):
                            _batch = _rows[_i:_i+_batch_size]
                            _sb_sync.table("students").upsert(_batch, on_conflict="name").execute()
                    _del_msg = f"，已刪除 {len(_to_delete)} 筆" if _to_delete else ""
                    st.success(f"✅ 成功同步 {len(_rows)} 筆學生資料{_del_msg}！")
                    load_students_only.clear()
                else:
                    st.warning("⚠️ Google Sheets 無學生資料")
            except Exception as _e_sync:
                st.error(f"❌ 同步失敗：{_e_sync}")
                st.code("""-- 請先在 Supabase SQL Editor 執行以下建表語法：
CREATE TABLE IF NOT EXISTS students (
    id bigserial primary key,
    account text,
    password text,
    name text unique not null,
    group_id text,
    school_year text,
    version text,
    updated_at timestamptz default now()
);""", language="sql")

        st.divider()

        # ── 篩選 ──────────────────────────────────────────────────────────
        sa1, sa2 = st.columns(2)
        s_group_filter = sa1.selectbox(
            "班級/分組",
            ["全部"] + sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique().tolist()),
            key="t3_sgroup"
        )
        s_name_filter = sa2.text_input("🔍 姓名搜尋", placeholder="輸入姓名關鍵字", key="t3_sname")

        # 套用篩選
        df_s_show = df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])].copy()
        if s_group_filter != "全部":
            df_s_show = df_s_show[df_s_show['分組'] == s_group_filter]
        if s_name_filter.strip():
            df_s_show = df_s_show[df_s_show['姓名'].str.contains(s_name_filter.strip(), na=False)]

        # 帳號、密碼補零至4位，並移除無名欄位
        df_s_display = df_s_show.copy()
        # 移除 Unnamed 欄位
        df_s_display = df_s_display[[c for c in df_s_display.columns if not str(c).startswith('Unnamed')]]
        for col in ['帳號', '密碼']:
            if col in df_s_display.columns:
                df_s_display[col] = df_s_display[col].apply(
                    lambda v: str(v).split('.')[0].strip().zfill(4) if str(v).split('.')[0].strip().isdigit() else str(v)
                )

        st.caption(f"共 {len(df_s_display)} 位學生")
        st.dataframe(df_s_display.reset_index(drop=True), use_container_width=True)

        st.divider()
        st.subheader("🎤 朗讀紀錄明細")

        # ── 篩選條件 ──────────────────────────────────────────────────────
        f1, f2, f3 = st.columns(3)

        # 班級
        all_groups_t3  = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique().tolist())
        group_opts_t3  = ["全部"] + [_group_label(g) for g in all_groups_t3]
        group_map_t3   = {"全部": "全部", **{_group_label(g): g for g in all_groups_t3}}
        sel_t3_lbl     = f1.selectbox("👥 班級", group_opts_t3, key="t3_rgroup")
        t3_group       = group_map_t3.get(sel_t3_lbl, "全部")
        if t3_group == "全部":
            t3_pool = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['姓名'].tolist())
        else:
            t3_pool = sorted(df_s[df_s['分組'] == t3_group]['姓名'].tolist())

        # 姓名搜尋
        t3_name = f2.text_input("🔍 姓名搜尋", placeholder="輸入姓名關鍵字", key="t3_name")

        # 時間
        now_t3   = get_now()
        t3_time  = f3.selectbox("🕐 時間範圍", ["全部", "今日", "本週", "本月", "自訂"], key="t3_time")
        if t3_time == "今日":
            t3_from, t3_to = now_t3.date(), now_t3.date()
        elif t3_time == "本週":
            t3_from = (now_t3 - timedelta(days=now_t3.weekday())).date()
            t3_to   = now_t3.date()
        elif t3_time == "本月":
            t3_from = now_t3.date().replace(day=1)
            t3_to   = now_t3.date()
        elif t3_time == "自訂":
            dc1, dc2 = st.columns(2)
            t3_from = dc1.date_input("起始日", value=now_t3.date() - timedelta(days=7), key="t3_from")
            t3_to   = dc2.date_input("結束日", value=now_t3.date(), key="t3_to")
        else:
            t3_from, t3_to = None, None

        # 題目範圍
        st.markdown("**⚙️ 題目範圍（選填）**")
        qc = st.columns(5)
        t3_v_opts = ["全部"] + sorted(df_r['版本'].unique().tolist()) if not df_r.empty else ["全部"]
        t3_v = qc[0].selectbox("版本", t3_v_opts, key="t3_v")
        t3_u_src  = df_r[df_r['版本'] == t3_v] if (not df_r.empty and t3_v != "全部") else df_r
        t3_u_opts = ["全部"] + sorted(t3_u_src['單元'].unique().tolist()) if not df_r.empty else ["全部"]
        t3_u = qc[1].selectbox("單元", t3_u_opts, key="t3_u")
        t3_y_src  = t3_u_src[t3_u_src['單元'] == t3_u] if t3_u != "全部" else t3_u_src
        t3_y_opts = ["全部"] + sorted(t3_y_src['年度'].unique().tolist()) if not df_r.empty else ["全部"]
        t3_y = qc[2].selectbox("年度", t3_y_opts, key="t3_y")
        t3_b_src  = t3_y_src[t3_y_src['年度'] == t3_y] if t3_y != "全部" else t3_y_src
        t3_b_opts = ["全部"] + sorted(t3_b_src['冊編號'].unique().tolist()) if not df_r.empty else ["全部"]
        t3_b = qc[3].selectbox("冊編號", t3_b_opts, key="t3_b")
        t3_l_src  = t3_b_src[t3_b_src['冊編號'] == t3_b] if t3_b != "全部" else t3_b_src
        t3_l_opts = ["全部"] + sorted(t3_l_src['課編號'].unique().tolist()) if not df_r.empty else ["全部"]
        t3_l = qc[4].selectbox("課次", t3_l_opts, key="t3_l")

        # ── 套用篩選 ──────────────────────────────────────────────────────
        # 姓名過濾
        if t3_name.strip():
            t3_pool = [n for n in t3_pool if t3_name.strip() in n]

        if not df_l.empty and '題目ID' in df_l.columns:
            reading_logs = df_l[
                (df_l['姓名'].isin(t3_pool)) &
                (df_l['結果'] == '🎤 朗讀')
            ].copy()
            reading_logs['時間_dt'] = pd.to_datetime(reading_logs['時間'], errors='coerce')

            if t3_from:
                reading_logs = reading_logs[reading_logs['時間_dt'].dt.date >= t3_from]
                reading_logs = reading_logs[reading_logs['時間_dt'].dt.date <= t3_to]

            # 題目範圍：R_版本_年度_冊編號_單元_課編號_句編號
            if t3_v != "全部":
                reading_logs = reading_logs[reading_logs['題目ID'].str.contains(f"_{t3_v}_", na=False) | reading_logs['題目ID'].str.startswith(f"R_{t3_v}_", na=False)]
            if t3_b != "全部":
                reading_logs = reading_logs[reading_logs['題目ID'].str.contains(f"_{t3_b}_", na=False)]
            if t3_l != "全部":
                reading_logs = reading_logs[reading_logs['題目ID'].str.contains(f"_{t3_l}_", na=False)]

            reading_logs = reading_logs.sort_values('時間', ascending=False).drop(columns=['時間_dt'], errors='ignore')
        else:
            reading_logs = pd.DataFrame()

        st.caption(f"共 {len(reading_logs)} 筆紀錄")

        if reading_logs.empty:
            st.info("無符合條件的朗讀紀錄。")
        else:
            for stu in t3_pool:
                stu_logs = reading_logs[reading_logs['姓名'] == stu]
                if stu_logs.empty:
                    continue
                with st.expander(f"👤 {stu}　共 {len(stu_logs)} 筆", expanded=False):
                    display_cols = [c for c in ['時間', '題目ID', '學生答案', '分數'] if c in stu_logs.columns]
                    st.dataframe(stu_logs[display_cols].reset_index(drop=True), use_container_width=True)

    # --------------------------------------------------------------------------
    # 🆕 【Tab 4：題目講解】
    # --------------------------------------------------------------------------
    with t3:
        @st.fragment
        def _t3_topic_explanation():
            st.subheader("📖 題目講解")
            # 題目講解獨立更新鍵（需要 assignments + logs）
            # V2.9.578：答題紀錄（全班全部 logs）很大，開導師中心時先不載入，老師按了才讀
            if not st.session_state.get("t3_logs_on"):
                st.info("答題紀錄要按下面的按鈕才會載入（讓導師中心開得快一點）。"
                        "看學生作答紀錄也可以直接用「全班學習報告」。")
                if st.button("📥 載入答題紀錄", key="t3_logs_load", type="primary"):
                    st.session_state["t3_logs_on"] = True
                    st.rerun(scope="fragment")
                return
            _t3_col1, _t3_col2 = st.columns([5, 1])
            # 在 fragment 內獨立載入 logs
            _df_a_local = load_assignments()
            _df_l_local = _load_logs_cached()
            _t3_col1.caption(f"答題記錄：{len(_df_l_local)} 筆")
            if _t3_col2.button("🔄", key="t3_refresh", help="更新答題記錄"):
                st.rerun()
                return

            # fragment 內部使用局部變數
            df_a = _df_a_local
            df_l = _df_l_local

            # ── 篩選條件 ─────────────────────────────────────────────────────────
            import re as _re_t4
            all_students_t4 = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['姓名'].tolist()) if not df_s.empty and '姓名' in df_s.columns else []

            with st.form("rev_filter_form"):
                _fc1, _fc2 = st.columns(2)
                all_groups_t4 = sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique()) if not df_s.empty else []
                sel_grp_t4 = _fc1.selectbox("👥 班級/分組", ["（不限）"] + [_group_label(g) for g in all_groups_t4], key="rev_grp_t4")

                _all_tasks_t4 = ["（不限）"]
                _df_a_t4      = pd.DataFrame()
                if not df_a.empty and '任務名稱' in df_a.columns:
                    _df_a_t4 = df_a[df_a.get('狀態', pd.Series(dtype=str)).fillna('') != '已刪除'].copy()
                    _df_a_t4 = _df_a_t4[_df_a_t4['任務名稱'].str.contains(r'\[T\d+\]', regex=True, na=False)]
                    _all_tasks_t4 = ["（不限）"] + _sort_task_names(_df_a_t4['任務名稱'].tolist())

                sel_task_t4 = _fc2.selectbox("📋 選擇任務", _all_tasks_t4, key="rev_task_t4")
                sel_stus_t4 = st.multiselect("👤 學生（空白=全部）",
                    options=all_students_t4, default=[], key="rev_stus_t4")
                scope_t4 = st.radio("顯示範圍",
                    ["📚 全部題目", "✏️ 已經答題", "❌ 只看錯題", "❓ 只看未作答"],
                    horizontal=True, key="rev_scope_t4")
                _submitted = st.form_submit_button("🔍 套用篩選", use_container_width=True, type="primary")
                if _submitted:
                    for _k in [k for k in list(st.session_state.keys()) if k.startswith('_t4_')]:
                        del st.session_state[_k]


            # 取得班級值
            _grp_map_t4   = {_group_label(g): g for g in (sorted(df_s[~df_s['分組'].isin(['ADMIN','TEACHER'])]['分組'].unique()) if not df_s.empty else [])}
            rev_group_t4  = _grp_map_t4.get(sel_grp_t4, "")
            _default_stus = sorted(df_s[df_s['分組'] == rev_group_t4]['姓名'].tolist()) if rev_group_t4 else all_students_t4
            target_stus_t4 = sel_stus_t4 if sel_stus_t4 else _default_stus
            task_ids_t4   = None
            rev_tid_t4    = ""

            if sel_task_t4 != "（不限）" and not _df_a_t4.empty:
                _tr = _df_a_t4[_df_a_t4['任務名稱'] == sel_task_t4]
                if not _tr.empty:
                    _ids_str    = str(_tr.iloc[0].get('題目ID清單','') or '')
                    task_ids_t4 = set(q.strip() for q in _ids_str.split(',') if q.strip() and q.strip() != 'nan')
                    rev_tid_t4  = str(_tr.iloc[0].get('任務編號','') or '')
                    if not rev_tid_t4:
                        _m = _re_t4.search(r'\[T\d+\]', sel_task_t4)
                        if _m: rev_tid_t4 = 'T' + _m.group(1)
                    st.info(f"📋 此任務共 {len(task_ids_t4)} 題")

            # 快取 key：用 hash 縮短（避免學生名單很長）
            import hashlib as _hl
            _stus_hash = _hl.md5(','.join(sorted(target_stus_t4)).encode()).hexdigest()[:8]
            _t4_key = f"_t4_{sel_task_t4}_{rev_group_t4}_{_stus_hash}"
            # 清除舊快取
            for _old_k in [k for k in list(st.session_state.keys()) if k.startswith('_t4_') and k != _t4_key]:
                del st.session_state[_old_k]

            if _t4_key not in st.session_state:
                def _apply_scope_t4_inner(df_in, logs_in):
                    if df_in.empty or '題目ID' not in df_in.columns: return df_in
                    if logs_in.empty or '題目ID' not in logs_in.columns:
                        if scope_t4 in ("✏️ 已經答題", "❌ 只看錯題"):
                            return pd.DataFrame()  # 沒有 logs 就沒有已答/錯題
                        return df_in
                    answered = set(logs_in['題目ID'].tolist())
                    # 錯題：結果包含❌，且排除練習模式
                    _err_logs = logs_in[
                        logs_in['結果'].fillna('').str.contains('❌', na=False) &
                        ~logs_in['結果'].fillna('').str.contains('練習', na=False)
                    ]
                    wrong = set(_err_logs['題目ID'].tolist())
                    if scope_t4 == "✏️ 已經答題":   return df_in[df_in['題目ID'].isin(answered)]
                    elif scope_t4 == "❌ 只看錯題":  return df_in[df_in['題目ID'].isin(wrong)]
                    elif scope_t4 == "❓ 只看未作答": return df_in[~df_in['題目ID'].isin(answered)]
                    return df_in

                _all_logs = _df_l_local[_df_l_local['姓名'].isin(target_stus_t4)].copy() if not _df_l_local.empty else pd.DataFrame()
                if not _all_logs.empty and '題目ID' in _all_logs.columns:
                    _task_orig_ids = task_ids_t4 or set()
                    # 先用題目ID + 任務名稱比對
                    _cond = pd.Series(False, index=_all_logs.index)
                    if _task_orig_ids:
                        _cond = _cond | _all_logs['題目ID'].isin(_task_orig_ids)
                    if rev_tid_t4 and '任務名稱' in _all_logs.columns:
                        _cond = _cond | (_all_logs['任務名稱'].fillna('') == rev_tid_t4)
                    _fl = _all_logs[_cond]
                    # 若找不到，用後三段模糊比對
                    if _fl.empty and _task_orig_ids:
                        _short_ids = set('_'.join(qid.split('_')[-3:]) for qid in _task_orig_ids)
                        _all_logs['_short'] = _all_logs['題目ID'].apply(lambda x: '_'.join(str(x).split('_')[-3:]))
                        _fl = _all_logs[_all_logs['_short'].isin(_short_ids)]
                        _all_logs = _all_logs.drop(columns=['_short'], errors='ignore')
                    if not _fl.empty:
                        _all_logs = _fl.drop(columns=['_short'], errors='ignore')
                    elif not rev_tid_t4 and not _task_orig_ids:
                        pass  # 沒有任何篩選條件，保留全部
                    else:
                        _all_logs = pd.DataFrame()  # 有條件但找不到，設空



                def _qid(r, prefix=""): return f"{prefix}{r['版本']}_{r['年度']}_{r['冊編號']}_{r.get('單元','')}_{r['課編號']}_{r['句編號']}"

                with st.spinner("🔄 計算中，請稍候..."):
                    def _get(df_src, pfx=""):
                        if task_ids_t4 is None or df_src.empty: return pd.DataFrame()
                        d = df_src.copy()
                        # 向量化 ID 產生（比 apply 快 3-5 倍）
                        d['題目ID'] = (pfx +
                            d['版本'].astype(str) + '_' +
                            d['年度'].astype(str) + '_' +
                            d['冊編號'].astype(str) + '_' +
                            d.get('單元', pd.Series([''] * len(d))).astype(str) + '_' +
                            d['課編號'].astype(str) + '_' +
                            d['句編號'].astype(str)
                        )
                        return d[d['題目ID'].isin(task_ids_t4)].copy()  # scope applied on retrieval
                    _mcq2 = df_mcq.copy()
                    _mcq2['題目ID'] = (
                        _mcq2['版本'].astype(str) + '_' + _mcq2['年度'].astype(str) + '_' +
                        _mcq2['冊編號'].astype(str) + '_' + _mcq2['單元'].astype(str) + '_' +
                        _mcq2['課編號'].astype(str) + '_' + _mcq2['句編號'].astype(str)
                    )
                    _rev_mcq = _mcq2[_mcq2['題目ID'].isin(task_ids_t4)].copy() if task_ids_t4 else pd.DataFrame()  # scope applied on retrieval
                    _rev_q   = _get(df_q)
                    _rev_rm  = _get(df_rm, "RM_")
                    _rev_r   = _get(df_r,  "R_")
                    _rev_v   = _get(df_v,  "V_")

                st.session_state[_t4_key] = {
                    'mcq': _mcq2[_mcq2['題目ID'].isin(task_ids_t4)].copy() if task_ids_t4 else _rev_mcq,
                    'q': _get(df_q) if False else _rev_q,  # already computed
                    'rm': _rev_rm, 'r': _rev_r, 'v': _rev_v, 'logs': _all_logs
                }

            _cached      = st.session_state[_t4_key]
            df_rev_mcq   = _cached['mcq']
            df_rev_q2    = _cached['q']
            df_rev_rm    = _cached['rm']
            df_rev_r     = _cached['r']
            df_rev_v     = _cached['v']
            all_logs_t4  = _cached['logs']

            def _apply_scope_t4(df_in, logs_in):
                """從快取取出後套用 scope 篩選"""
                if df_in.empty or '題目ID' not in df_in.columns: return df_in
                _logs = all_logs_t4 if all_logs_t4 is not None and not all_logs_t4.empty else logs_in
                if _logs.empty or '題目ID' not in _logs.columns:
                    if scope_t4 in ("✏️ 已經答題", "❌ 只看錯題"):
                        return pd.DataFrame()
                    return df_in
                _err_logs = _logs[
                    _logs['結果'].fillna('').str.contains('❌', na=False) &
                    ~_logs['結果'].fillna('').str.contains('練習', na=False)
                ]
                wrong    = set(_err_logs['題目ID'].tolist())
                _ans_logs = _logs[~_logs['結果'].fillna('').str.contains('📖', na=False)]
                answered  = set(_ans_logs['題目ID'].tolist())
                if scope_t4 == "✏️ 已經答題":   return df_in[df_in['題目ID'].isin(answered)]
                elif scope_t4 == "❌ 只看錯題":  return df_in[df_in['題目ID'].isin(wrong)]
                elif scope_t4 == "❓ 只看未作答": return df_in[~df_in['題目ID'].isin(answered)]
                return df_in





            if task_ids_t4 is not None:
                df_mcq2 = df_mcq.copy() if not df_mcq.empty else pd.DataFrame()
                if not df_mcq2.empty:
                    df_mcq2['題目ID'] = _rowmap(df_mcq2, lambda r: f"{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                    df_rev_mcq = df_mcq2[df_mcq2['題目ID'].isin(task_ids_t4)].copy()
                else:
                    df_rev_mcq = pd.DataFrame()
            else:
                st.info("請先選擇任務後套用篩選，即可顯示單選題講解。")
                df_rev_mcq = pd.DataFrame()

            if df_rev_mcq.empty:
                st.info("此範圍尚無單選題。")
            else:
                mcq_logs = _df_l_local[_df_l_local['姓名'].isin(target_stus_t4)].copy() if not _df_l_local.empty else pd.DataFrame()
                if not mcq_logs.empty and '題目ID' in mcq_logs.columns:
                    _fl = mcq_logs[
                        mcq_logs['題目ID'].isin(task_ids_t4 or set()) |
                        (mcq_logs['任務名稱'].fillna('') == rev_tid_t4)
                    ]
                    if not _fl.empty: mcq_logs = _fl
                df_rev_mcq = _apply_scope_t4(df_rev_mcq, all_logs_t4)
                st.markdown(f"**共 {len(df_rev_mcq)} 題**")
                _rev_summary = f"👥 {_group_label(rev_group_t4)}／{len(target_stus_t4)} 位　🔍 {scope_t4}"
                st.info(_rev_summary)
                total_rev = len(df_rev_mcq)
                st.caption(f"共 {total_rev} 題")
                df_rev_page = df_rev_mcq

                for _qi, (_, qrow) in enumerate(df_rev_page.iterrows()):
                    qid     = qrow.get('題目ID','')
                    q_title = str(qrow.get('單選題目') or qrow.get('中文題目') or '').strip()
                    q_ans   = str(qrow.get('單選答案') or qrow.get('英文答案') or '').strip()
                    q_analysis = str(qrow.get('解析') or '').strip()
                    opts_html = ""
                    for opt in ['A','B','C','D']:
                        ov = str(qrow.get(f'選項{opt}') or '').strip()
                        if ov: opts_html += f"({opt}) {ov}　"
                    label = f"句{qrow.get('句編號','')}｜{q_title[:30]}{'…' if len(q_title)>30 else ''}"
                    with st.expander(label, expanded=True):
                        st.markdown(f"<div style='font-size:1.1rem;font-weight:600;padding:8px 0;white-space:pre-wrap;'>{q_title}</div>", unsafe_allow_html=True)
                        if opts_html: st.caption(opts_html)
                        st.markdown(f"<div style='color:green;padding:4px 0;'>✅ 正確答案：{q_ans}</div>", unsafe_allow_html=True)
                        if q_analysis: st.info(f"📝 解析：{q_analysis}")
                        st.divider()
                        for stu in target_stus_t4:
                            stu_rows = mcq_logs[(mcq_logs['姓名']==stu) & (mcq_logs['題目ID']==qid) & (~mcq_logs['結果'].str.contains('📖',na=False))] if not mcq_logs.empty else pd.DataFrame()
                            stu_rev  = mcq_logs[(mcq_logs['姓名']==stu) & (mcq_logs['題目ID']==qid) & (mcq_logs['結果'].str.contains('📖',na=False))] if not mcq_logs.empty else pd.DataFrame()
                            if stu_rows.empty:
                                st.markdown(f"　👤 **{stu}**：尚未作答")
                            else:
                                lines_s = []
                                for _, r in stu_rows.iterrows():
                                    t_str = str(r.get('時間',''))[:16]
                                    lines_s.append(f"{r.get('結果','—')} _{t_str}_")
                                st.markdown(f"　👤 **{stu}**：" + "　／　".join(lines_s))
                            if not stu_rev.empty:
                                rev_ls = [f"{r.get('結果','')} _{str(r.get('時間',''))[:16]}_" for _, r in stu_rev.iterrows()]
                                st.markdown(f"　　　　　" + "　／　".join(rev_ls))
                        btn_key = f"rev_done_mcq_{_qi}_{qid}"
                        if st.button("📖 講解完成，寫入紀錄", key=btn_key, type="primary", use_container_width=True):
                            now_str = get_now().strftime("%Y-%m-%d %H:%M:%S")
                            rows_log = [{"時間": now_str, "姓名": stu, "分組": rev_group_t4, "題目ID": qid, "結果": "📖 講解", "學生答案": ""} for stu in target_stus_t4]
                            if append_to_sheet("logs", pd.DataFrame(rows_log)):
                                st.success(f"✅ 已為 {len(target_stus_t4)} 位學生寫入講解紀錄！")

            # ── Tab2: 重組講解 ────────────────────────────────────────────────
            st.divider()
            st.markdown("### ✏️ 重組題")
        
            if task_ids_t4 is not None:
                df_q2 = df_q.copy()
                df_q2['題目ID'] = _rowmap(df_q2, lambda r: f"{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                df_rev_q2 = df_q2[df_q2['題目ID'].isin(task_ids_t4)].copy()
            else:
                st.info("請先選擇任務後套用篩選，即可顯示重組題講解。")
                df_rev_q2 = pd.DataFrame()

            if df_rev_q2.empty:
                st.info("此範圍尚無重組題。")
            else:
                q_logs = _df_l_local[_df_l_local['姓名'].isin(target_stus_t4)].copy() if not _df_l_local.empty else pd.DataFrame()
                if not q_logs.empty and '題目ID' in q_logs.columns:
                    _fl = q_logs[
                        q_logs['題目ID'].isin(task_ids_t4 or set()) |
                        (q_logs['任務名稱'].fillna('') == rev_tid_t4)
                    ]
                    if not _fl.empty: q_logs = _fl
                df_rev_q2 = _apply_scope_t4(df_rev_q2, all_logs_t4)
                st.markdown(f"**共 {len(df_rev_q2)} 題**")
                st.info(f"👥 {_group_label(rev_group_t4)}／{len(target_stus_t4)} 位　🔍 {scope_t4}")
                total_rev = len(df_rev_q2)
                st.caption(f"共 {total_rev} 題")
                df_rev_page = df_rev_q2

                for _qi, (_, qrow) in enumerate(df_rev_page.iterrows()):
                    qid     = qrow.get('題目ID','')
                    q_title = str(qrow.get('重組中文題目') or qrow.get('中文題目') or '').strip()
                    q_ans   = str(qrow.get('重組英文答案') or qrow.get('英文答案') or '').strip()
                    label   = f"句{qrow.get('句編號','')}｜{q_title[:30]}{'…' if len(q_title)>30 else ''}"
                    with st.expander(label, expanded=True):
                        st.markdown(f"<div style='font-size:1.1rem;font-weight:600;padding:8px 0;'>{q_title}</div>", unsafe_allow_html=True)
                        st.markdown(f"<div style='color:green;padding:4px 0;'>✅ {q_ans}</div>", unsafe_allow_html=True)
                        st.divider()
                        for stu in target_stus_t4:
                            stu_rows = q_logs[(q_logs['姓名']==stu) & (q_logs['題目ID']==qid) & (~q_logs['結果'].str.contains('📖',na=False))] if not q_logs.empty else pd.DataFrame()
                            stu_rev  = q_logs[(q_logs['姓名']==stu) & (q_logs['題目ID']==qid) & (q_logs['結果'].str.contains('📖',na=False))] if not q_logs.empty else pd.DataFrame()
                            if stu_rows.empty:
                                st.markdown(f"　👤 **{stu}**：尚未作答")
                            else:
                                lines_s = [f"{r.get('結果','—')} _{str(r.get('時間',''))[:16]}_" for _, r in stu_rows.iterrows()]
                                st.markdown(f"　👤 **{stu}**：" + "　／　".join(lines_s))
                            if not stu_rev.empty:
                                rev_ls = [f"{r.get('結果','')} _{str(r.get('時間',''))[:16]}_" for _, r in stu_rev.iterrows()]
                                st.markdown(f"　　　　　" + "　／　".join(rev_ls))
                        btn_key = f"rev_done_q_{_qi}_{qid}"
                        if st.button("📖 講解完成，寫入紀錄", key=btn_key, type="primary", use_container_width=True):
                            now_str = get_now().strftime("%Y-%m-%d %H:%M:%S")
                            rows_log = [{"時間": now_str, "姓名": stu, "分組": rev_group_t4, "題目ID": qid, "結果": "📖 講解", "學生答案": ""} for stu in target_stus_t4]
                            if append_to_sheet("logs", pd.DataFrame(rows_log)):
                                st.success(f"✅ 已為 {len(target_stus_t4)} 位學生寫入講解紀錄！")

            # ── Tab3: 閱讀單句講解 ────────────────────────────────────────────
            st.divider()
            st.markdown("### 📖 閱讀單句")
        
            if task_ids_t4 is not None:
                df_rm2 = df_rm.copy() if not df_rm.empty else pd.DataFrame()
                if not df_rm2.empty:
                    df_rm2['題目ID'] = _rowmap(df_rm2, lambda r: f"RM_{r['版本']}_{r['年度']}_{r['冊編號']}_{r['單元']}_{r['課編號']}_{r['句編號']}")
                    df_rev_rm = df_rm2[df_rm2['題目ID'].isin(task_ids_t4)].copy()
                else:
                    df_rev_rm = pd.DataFrame()
            else:
                st.info("請先選擇任務後套用篩選，即可顯示閱讀單句題講解。")
                df_rev_rm = pd.DataFrame()
            if not df_rev_rm.empty:
                rm_logs = _df_l_local[_df_l_local['姓名'].isin(target_stus_t4)].copy() if not _df_l_local.empty else pd.DataFrame()
                if not rm_logs.empty and '題目ID' in rm_logs.columns:
                    _fl = rm_logs[
                        rm_logs['題目ID'].isin(task_ids_t4 or set()) |
                        (rm_logs['任務名稱'].fillna('') == rev_tid_t4)
                    ]
                    if not _fl.empty: rm_logs = _fl
                df_rev_rm = _apply_scope_t4(df_rev_rm, all_logs_t4)
                st.markdown(f"**共 {len(df_rev_rm)} 題**")
                st.info(f"👥 {_group_label(rev_group_t4)}／{len(target_stus_t4)} 位　🔍 {scope_t4}")
                total_rev = len(df_rev_rm)
                st.caption(f"共 {total_rev} 題")
                df_rev_page = df_rev_rm

                for _qi, (_, qrow) in enumerate(df_rev_page.iterrows()):
                    qid      = qrow.get('題目ID','')
                    passage  = str(qrow.get('答案') or '').strip()
                    question = str(qrow.get('題目') or '').strip()
                    correct  = str(qrow.get('正確選項列出') or '').strip()
                    analysis = str(qrow.get('解析') or '').strip()
                    label    = f"句{qrow.get('句編號','')}｜{question[:30]}{'…' if len(question)>30 else ''}"
                    with st.expander(label, expanded=True):
                        if passage: st.markdown(RM_PASSAGE_CSS + _rm_passage_html(passage), unsafe_allow_html=True)
                        _rev_img = _get_reading_image(qrow.get('圖片', ''))
                        if _rev_img: st.image(_rev_img)
                        st.markdown(f"**{question}**")
                        opts_html = "　".join([f"({o}) {str(qrow.get(f'選項{o}') or '').strip()}" for o in ['A','B','C','D'] if qrow.get(f'選項{o}')])
                        if opts_html: st.caption(opts_html)
                        st.markdown(f"<div style='color:green;padding:4px 0;'>✅ 正確答案：{correct}</div>", unsafe_allow_html=True)
                        if analysis: st.info(f"📝 {analysis}")
                        st.divider()
                        for stu in target_stus_t4:
                            stu_rows = rm_logs[(rm_logs['姓名']==stu)&(rm_logs['題目ID']==qid)&(~rm_logs['結果'].str.contains('📖',na=False))] if not rm_logs.empty else pd.DataFrame()
                            if stu_rows.empty:
                                st.markdown(f"　👤 **{stu}**：尚未作答")
                            else:
                                lines_s = [f"{r.get('結果','—')} _{str(r.get('時間',''))[:16]}_" for _, r in stu_rows.iterrows()]
                                st.markdown(f"　👤 **{stu}**：" + "　／　".join(lines_s))
                        btn_key = f"rev_done_rm_{_qi}_{qid}"
                        if st.button("📖 講解完成，寫入紀錄", key=btn_key, type="primary", use_container_width=True):
                            now_str = get_now().strftime("%Y-%m-%d %H:%M:%S")
                            rows_log = [{"時間": now_str, "姓名": stu, "分組": rev_group_t4, "題目ID": qid, "結果": "📖 講解", "學生答案": ""} for stu in target_stus_t4]
                            if append_to_sheet("logs", pd.DataFrame(rows_log)):
                                st.success(f"✅ 已為 {len(target_stus_t4)} 位學生寫入講解紀錄！")

            # ── 朗讀講解 ──────────────────────────────────────────────────────
            st.divider()
            st.markdown("### 🎤 朗讀")
        
            if task_ids_t4 is not None:
                df_r2 = df_r.copy() if not df_r.empty else pd.DataFrame()
                if not df_r2.empty:
                    df_r2['題目ID'] = _rowmap(df_r2, lambda r: f"R_{r['版本']}_{r['年度']}_{r['冊編號']}_{r.get('單元','')}_{r['課編號']}_{r['句編號']}")
                    df_rev_r = df_r2[df_r2['題目ID'].isin(task_ids_t4)].copy()
            else:
                st.info("請先選擇任務後套用篩選，即可顯示朗讀題講解。")
                df_rev_r = pd.DataFrame()

            if not df_rev_r.empty:
                r_logs = _df_l_local[_df_l_local['姓名'].isin(target_stus_t4)].copy() if not _df_l_local.empty else pd.DataFrame()
                if not r_logs.empty and '題目ID' in r_logs.columns:
                    _fl = r_logs[
                        r_logs['題目ID'].isin(task_ids_t4 or set()) |
                        (r_logs['任務名稱'].fillna('') == rev_tid_t4)
                    ]
                    if not _fl.empty: r_logs = _fl
                df_rev_r = _apply_scope_t4(df_rev_r, all_logs_t4)
                st.markdown(f"**共 {len(df_rev_r)} 題**")
                st.info(f"👥 {_group_label(rev_group_t4)}／{len(target_stus_t4)} 位")
                st.caption(f"共 {len(df_rev_r)} 題")
                df_rev_page = df_rev_r
                for _qi, (_, qrow) in enumerate(df_rev_page.iterrows()):
                    qid       = qrow.get('題目ID','')
                    read_text = str(qrow.get('朗讀句子') or qrow.get('英文句子') or '').strip()
                    label     = f"句{qrow.get('句編號','')}｜{read_text[:30]}{'…' if len(read_text)>30 else ''}"
                    with st.expander(label, expanded=True):
                        st.markdown(f"<div style='font-size:1.2rem;font-weight:600;padding:8px 0;'>{read_text}</div>", unsafe_allow_html=True)
                        st.divider()
                        for stu in target_stus_t4:
                            stu_rows = r_logs[(r_logs['姓名']==stu)&(r_logs['題目ID']==qid)&(r_logs['結果']=='🎤 朗讀')] if not r_logs.empty else pd.DataFrame()
                            if stu_rows.empty:
                                st.markdown(f"　👤 **{stu}**：尚未朗讀")
                            else:
                                lines_s = [f"🎤 {r.get('分數','')}分 _{str(r.get('時間',''))[:16]}_" for _, r in stu_rows.sort_values('時間').iterrows()]
                                st.markdown(f"　👤 **{stu}**：" + "　／　".join(lines_s))
                        btn_key = f"rev_done_r_{_qi}_{qid}"
                        if st.button("📖 講解完成，寫入紀錄", key=btn_key, type="primary", use_container_width=True):
                            now_str = get_now().strftime("%Y-%m-%d %H:%M:%S")
                            rows_log = [{"時間": now_str, "姓名": stu, "分組": rev_group_t4, "題目ID": qid, "結果": "📖 講解", "學生答案": ""} for stu in target_stus_t4]
                            if append_to_sheet("logs", pd.DataFrame(rows_log)):
                                st.success(f"✅ 已為 {len(target_stus_t4)} 位學生寫入講解紀錄！")

            # ── Tab5: 拼單字講解 ──────────────────────────────────────────────
            st.divider()
            st.markdown("### 🔤 拼單字")
        
            if task_ids_t4 is not None:
                df_v2 = df_v.copy() if not df_v.empty else pd.DataFrame()
                if not df_v2.empty:
                    df_v2['題目ID'] = _rowmap(df_v2, lambda r: f"V_{r['版本']}_{r['年度']}_{r['冊編號']}_{r.get('單元','')}_{r['課編號']}_{r['句編號']}")
                    df_rev_v = df_v2[df_v2['題目ID'].isin(task_ids_t4)].copy()
            else:
                st.info("請先選擇任務後套用篩選，即可顯示拼單字題講解。")
                df_rev_v = pd.DataFrame()

            if not df_rev_v.empty:
                v_logs = _df_l_local[_df_l_local['姓名'].isin(target_stus_t4)].copy() if not _df_l_local.empty else pd.DataFrame()
                if not v_logs.empty and '題目ID' in v_logs.columns:
                    _fl = v_logs[
                        v_logs['題目ID'].isin(task_ids_t4 or set()) |
                        (v_logs['任務名稱'].fillna('') == rev_tid_t4)
                    ]
                    if not _fl.empty: v_logs = _fl
                df_rev_v = _apply_scope_t4(df_rev_v, all_logs_t4)
                st.markdown(f"**共 {len(df_rev_v)} 題**")
                st.info(f"👥 {_group_label(rev_group_t4)}／{len(target_stus_t4)} 位")
                st.caption(f"共 {len(df_rev_v)} 題")
                df_rev_page = df_rev_v
                for _qi, (_, qrow) in enumerate(df_rev_page.iterrows()):
                    qid     = qrow.get('題目ID','')
                    word    = str(qrow.get('英文單字') or '').strip()
                    meaning = str(qrow.get('中文意思') or '').strip()
                    label   = f"句{qrow.get('句編號','')}｜{meaning}　{word}"
                    with st.expander(label, expanded=True):
                        st.markdown(f"<div style='font-size:1.1rem;font-weight:600;'>{meaning}</div>", unsafe_allow_html=True)
                        st.markdown(f"<div style='color:green;'>✅ {word}</div>", unsafe_allow_html=True)
                        st.divider()
                        for stu in target_stus_t4:
                            stu_rows = v_logs[(v_logs['姓名']==stu)&(v_logs['題目ID']==qid)&(~v_logs['結果'].str.contains('📖',na=False))] if not v_logs.empty else pd.DataFrame()
                            if stu_rows.empty:
                                st.markdown(f"　👤 **{stu}**：尚未作答")
                            else:
                                lines_s = [f"{r.get('結果','—')} _{str(r.get('時間',''))[:16]}_" for _, r in stu_rows.iterrows()]
                                st.markdown(f"　👤 **{stu}**：" + "　／　".join(lines_s))
                        btn_key = f"rev_done_v_{_qi}_{qid}"
                        if st.button("📖 講解完成，寫入紀錄", key=btn_key, type="primary", use_container_width=True):
                            now_str = get_now().strftime("%Y-%m-%d %H:%M:%S")
                            rows_log = [{"時間": now_str, "姓名": stu, "分組": rev_group_t4, "題目ID": qid, "結果": "📖 講解", "學生答案": ""} for stu in target_stus_t4]
                            if append_to_sheet("logs", pd.DataFrame(rows_log)):
                                st.success(f"✅ 已為 {len(target_stus_t4)} 位學生寫入講解紀錄！")
            st.divider()
        _t3_topic_explanation()

    with t4:
        st.subheader("🏆 競賽結果")

        # 選競賽任務
        _df_a_rt = pd.DataFrame()
        _race_opts = ["（請選擇競賽任務）"]
        if not df_a.empty and '任務名稱' in df_a.columns and '類型' in df_a.columns:
            _df_a_rt = df_a[df_a['類型'].fillna('') == '競賽'].copy()
            if not _df_a_rt.empty:
                _race_opts = ["（請選擇競賽任務）"] + _sort_task_names(_df_a_rt['任務名稱'].tolist())

        _sel_race = st.selectbox("📋 選擇競賽任務", _race_opts, key="t4_race_sel")

        if _sel_race == "（請選擇競賽任務）":
            st.info("請選擇競賽任務查看結果。")
        else:
            _rt4_col1, _rt4_col2 = st.columns([4, 1])
            _rt4_col1.caption("競賽結果即時統計")
            if _rt4_col2.button("🔄 更新", key="t4_race_refresh", use_container_width=True):
                st.session_state.pop('_race_result_cache', None)

            _race_cache_key = f"_race_result_{_sel_race}"
            if _race_cache_key not in st.session_state:
                _race_row  = _df_a_rt[_df_a_rt['任務名稱'] == _sel_race].iloc[0]
                _race_qids_str = str(_race_row.get('題目ID清單','') or '')
                _race_qids = set(q.strip() for q in _race_qids_str.split(',') if q.strip() and q.strip() != 'nan')
                # V2.9.611：只讀這場競賽題目的紀錄
                _df_l_race = _load_logs_for_qids(",".join(sorted(_race_qids)), str(_race_row.get('任務編號','') or '')) if _race_qids else pd.DataFrame()
                if _df_l_race is None:
                    _df_l_race = _get_df_l()
                _total_q   = len(_race_qids)

                # 篩選此競賽的 logs
                _rt_logs = pd.DataFrame()
                if not _df_l_race.empty and _race_qids:
                    _rev_tid = str(_race_row.get('任務編號','') or '')
                    _rt_logs = _df_l_race[
                        _df_l_race['題目ID'].isin(_race_qids) |
                        (_df_l_race['任務名稱'].fillna('') == _rev_tid)
                    ].copy()

                # 計算排名
                _rank_data = []
                if not _rt_logs.empty and '時間' in _rt_logs.columns:
                    for _stu, _sg in _rt_logs.groupby('姓名'):
                        _sg = _sg.sort_values('時間')
                        try:
                            _times = pd.to_datetime(_sg['時間'])
                            _gaps  = _times.diff().dt.total_seconds().fillna(9999)
                            _sg = _sg.copy()
                            _sg['參賽次'] = (_gaps > 300).cumsum() + 1
                        except:
                            _sg['參賽次'] = 1
                        for _ano, _ag in _sg.groupby('參賽次'):
                            _s_answered = set(_ag[~_ag['結果'].fillna('').str.contains('📖|練習')]['題目ID'].tolist())
                            _s_correct  = set(_ag[_ag['結果'].fillna('').str.contains('✅')]['題目ID'].tolist())
                            _s_wrong    = _s_answered - _s_correct
                            _s_acc      = len(_s_correct) / _total_q if _total_q else 0
                            _s_time = 9999
                            if len(_ag) >= 2:
                                try:
                                    _t_sorted = pd.to_datetime(_ag['時間']).sort_values()
                                    _s_time   = (_t_sorted.iloc[-1] - _t_sorted.iloc[0]).total_seconds()
                                except:
                                    pass
                            _rank_data.append({
                                '姓名': _stu,
                                '次數': int(_ano),
                                '答題數': len(_s_answered),
                                '答對數': len(_s_correct),
                                '答錯數': len(_s_wrong),
                                '正確率': _s_acc,
                                '作答秒數': _s_time,
                            })

                st.session_state[_race_cache_key] = {
                    'rank_data': _rank_data,
                    'total_q': _total_q,
                }

            _rc = st.session_state.get(_race_cache_key, {})
            _rank_data = _rc.get('rank_data', [])
            _total_q   = _rc.get('total_q', 0)

            if not _rank_data:
                st.info("目前尚無學生作答記錄。")
            else:
                _rank_df = pd.DataFrame(_rank_data).sort_values(
                    ['正確率', '作答秒數'], ascending=[False, True]
                ).reset_index(drop=True)
                _rank_df.index += 1
                _rank_df['正確率']  = _rank_df['正確率'].apply(lambda x: f"{int(x*100)}%")
                _rank_df['作答時間'] = _rank_df['作答秒數'].apply(
                    lambda x: f"{int(x//60)}分{int(x%60):02d}秒" if x < 9000 else "—"
                )
                _rank_df = _rank_df[['姓名','次數','答題數','答對數','答錯數','正確率','作答時間']]

                st.caption(f"共 {len(_rank_df)} 位學生作答　總題數：{_total_q} 題")
                st.dataframe(_rank_df, use_container_width=True, hide_index=False)

    with t5:
        # V2.9.555：對話練習（圖卡管理／指派／學生紀錄）
        if dlgp is None:
            st.error("對話練習模組載入失敗：" + _DLG_ERR)
        else:
            dlgp.render_teacher(_dlg_ctx())

    st.stop()

# ------------------------------------------------------------------------------
# 📦 【盒子 C：練習範圍設定】
# ------------------------------------------------------------------------------
if not st.session_state.quiz_loaded:

    # V2.9.591：朗讀測驗結束 → 全部錄完的先一起評分，再列出結果
    if st.session_state.get("rd_batch"):
        _rd_batch_score()
    if st.session_state.get("rd_results"):
        _rd_mode_name = "📼 全部錄完一起評分" if st.session_state.get("rd_batch_mode") else \
            ("🏋️ 練習模式" if st.session_state.get("practice_mode") else "🎤 每題評分")
        st.session_state["rd_summary"] = {"mode": _rd_mode_name,
                                          "rows": [v for _, v in sorted(st.session_state["rd_results"].items())]}
        st.session_state["rd_results"] = {}
    st.session_state["rd_batch_mode"] = False
    if st.session_state.get("rd_summary"):
        _rd_render_summary()

    # ══════════════════════════════════════════════════════════════════════
    # 🆕 學生任務列表（登入後優先顯示）
    # ══════════════════════════════════════════════════════════════════════
    user_name = st.session_state.user_name
    today_dt  = get_now().date()
    _my_report_button("main")  # V2.9.620

    # V2.9.601：日文跟讀（只有指定帳號和老師看得到；正在練時這裡畫練習畫面並停止）
    if jpp is not None:
        try:
            def _jp_log(_r):
                _mode, _start = _r.pop("練習方式", ""), _r.pop("開始時間", "")
                _en = _to_en_logs(_r)
                if _mode:
                    _en["practice_mode"], _en["session_start"] = _mode, _start
                return _insert_log(get_supabase(), _en)
            jpp.render_entry(dict(_dlg_ctx(), log=_jp_log, now=get_now))
        except Exception as _e_jp:
            if type(_e_jp).__name__ in ("StopException", "RerunException", "RerunData"):
                raise
            if is_admin(st.session_state.group_id):
                st.error(f"日文跟讀發生錯誤：{type(_e_jp).__name__}: {_e_jp}")

    # V2.9.555：老師指派的對話練習列在最前面；正在練對話時這裡畫練習畫面並停止
    if dlgp is not None:
        try:
            dlgp.render_student_entry(_dlg_ctx())
        except Exception as _e_dlg2:
            if type(_e_dlg2).__name__ in ("StopException", "RerunException", "RerunData"):
                raise
            if is_admin(st.session_state.group_id):
                st.error(f"對話練習發生錯誤：{type(_e_dlg2).__name__}: {_e_dlg2}")

    # 找出指派給這位學生、未刪除、日期有效的任務
    my_tasks = []
    debug_info = []  # 除錯用
    if not df_a.empty:
        for _, arow in df_a.iterrows():
            task_n = str(arow.get('任務名稱', ''))
            # 過濾已刪除
            if str(arow.get('狀態', '')).strip() == '已刪除':
                debug_info.append(f"❌ {task_n}：已刪除")
                continue
            # 只顯示新格式任務（含 [Txxxxxxx] 編號前綴）
            import re as _re2
            if not _re2.search(r'\[T\d+\]', task_n):
                debug_info.append(f"❌ {task_n}：舊格式，略過")
                continue

            # 確認學生在指派名單中（ADMIN/TEACHER 跳過此檢查）
            if not is_admin(st.session_state.group_id):
                stu_str  = str(arow.get('指派學生', '') or arow.get('對象', '') or '')
                assigned = [s.strip() for s in stu_str.split(',') if s.strip()]
                if user_name not in assigned:
                    debug_info.append(f"❌ {task_n}：學生不在名單（名單：{stu_str[:50]}）")
                    continue

            # 日期範圍檢查
            try:
                end_str = str(arow.get('結束日期', '')).strip()
                if not end_str or end_str == 'nan':
                    debug_info.append(f"❌ {task_n}：無結束日期")
                    continue
                t_end = datetime.strptime(end_str, "%Y-%m-%d").date()
                if t_end < today_dt:
                    debug_info.append(f"❌ {task_n}：已過期（{end_str}）")
                    continue
            except Exception as e:
                debug_info.append(f"❌ {task_n}：日期格式錯誤（{e}）")
                continue

            debug_info.append(f"✅ {task_n}：符合條件")
            # 題目ID清單必須有資料才顯示
            task_ids_str = str(arow.get('題目ID清單', '') or '')
            valid_ids = [q.strip() for q in task_ids_str.split(',') if q.strip() and q.strip() != 'nan']
            if not valid_ids:
                debug_info.append(f"⚠️ {task_n}：符合條件但題目ID清單為空，不顯示")
                continue
            my_tasks.append(arow)

    # V2.9.628：先依題型，再依版本、年度、冊、課排序
    my_tasks.sort(key=lambda r: _task_sort_key(r.get('任務名稱', ''), r.get('類型', '')))
    _task_heads = [_task_head_no(r.get('任務名稱', ''), r.get('類型', '')) for r in my_tasks]

    if my_tasks:
        st.markdown("<h2 style='margin-bottom:0'>📋 我的任務</h2>", unsafe_allow_html=True)
        for _task_idx, arow in enumerate(my_tasks):
            _th = _task_heads[_task_idx]
            if _task_idx == 0 or _task_heads[_task_idx - 1] != _th:   # V2.9.628 題型標題
                st.markdown(f"<h3 style='margin:14px 0 4px;padding:6px 12px;border-left:6px solid #4a90d9;"
                            f"background:rgba(74,144,217,.12);border-radius:4px'>{_TASK_HEADS[_th]}"
                            f"<span style='font-size:.95rem;font-weight:400'>　{_task_heads.count(_th)} 個任務</span></h3>",
                            unsafe_allow_html=True)
            task_name    = arow.get('任務名稱', '未命名')
            task_id_key  = arow.get('任務編號', '') or ''
            # 若任務編號欄位空白，從任務名稱的 [Txxxxxxx] 提取
            if not task_id_key and task_name:
                import re as _re_tid
                _m = _re_tid.search(r'\[T(\d+)\]', task_name)
                if _m:
                    task_id_key = 'T' + _m.group(1)
            task_start   = str(arow.get('開始日期', '') or '')
            task_end     = str(arow.get('結束日期', '') or '')
            date_info    = f"{task_start} ～ {task_end}" if task_start else ""
            task_status  = str(arow.get('狀態', '進行中') or '')
            task_q_ids   = str(arow.get('題目ID清單', '') or '')
            # 預設值（避免任何路徑沒有賦值）
            done_cnt, all_done, my_done = 0, False, set()
            pending_ids, _start_idx_fwd, _is_practice = set(), 0, False
            # 過濾掉 nan 和空白
            raw_ids   = [q.strip() for q in task_q_ids.split(',') if q.strip() and q.strip() != 'nan']
            q_ids_set = set(raw_ids)  # 用於比對（set，去重）
            # q_ids_all 包含所有格式（有V_/無V_），用於 logs 比對
            q_ids_all = set()
            for qid in raw_ids:
                q_ids_all.add(qid)
                if qid.startswith('V_'):
                    q_ids_all.add(qid[2:])   # 無前綴版本
                elif not any(qid.startswith(p) for p in ('R_','RM_','LP_','LS_')):
                    q_ids_all.add(f"V_{qid}")  # 加 V_ 前綴版本
            task_q_count = len(raw_ids) if raw_ids else max(int(float(str(arow.get('題目數', 0) or 0))), 0)

            # 計算個人完成進度（混合任務：一般題答對 + 朗讀題有紀錄）
            task_type       = str(arow.get('類型', '一般'))
            is_race_task    = task_type == '競賽'
            is_reading_task = task_type == '朗讀'
            is_vocab_task   = task_type == '單字'
            is_mixed_task   = task_type == '混合'

            # 競賽模式 flag
            is_race_task    = task_type == '競賽'
            is_rm_task      = task_type == '閱讀單句'
            is_lp_task      = task_type == '聽力音標'
            is_ls_task      = task_type == '聽力重組'

            # V2.9.550：任務會反覆練習測驗，不再統計完成數
            my_done = set()
            done_cnt, all_done = 0, False

            # 競賽任務：不計算完成數，直接顯示開始按鈕
            if is_race_task:
                done_cnt, all_done = 0, False
            status_icon = "🏆" if is_race_task else ("🎤" if is_reading_task else "📘")
            if is_race_task:
                with st.expander(f"{status_icon} {task_name}　{date_info}", expanded=False):
                    _is_practice = False
                    btn_key = f"start_task_{_task_idx}_{task_name[:20]}"
                    if st.button("🏆 開始競賽", key=btn_key, type="primary", use_container_width=True):
                        import random as _rr
                        _race_records = []

                        def _race_qid(r, pfx=""):
                            return f"{pfx}{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}"

                        # 重組 + 單選（合併去重）
                        _rq2 = pd.concat([df_q, df_mcq.assign(_type='mcq')], ignore_index=True) if not df_mcq.empty else df_q.copy()
                        if not _rq2.empty:
                            _rq2 = _rq2.copy()
                            _rq2['題目ID'] = _rowmap(_rq2, lambda r: _race_qid(r))
                            _rq2 = _rq2.drop_duplicates(subset='題目ID', keep='last')
                            _m = _rq2[_rq2['題目ID'].isin(q_ids_set)].copy()
                            if not _m.empty: _race_records.extend(_m.to_dict('records'))
                        # 朗讀
                        if not df_r.empty:
                            _rr2 = df_r.copy()
                            _rr2['題目ID'] = _rowmap(_rr2, lambda r: _race_qid(r, "R_"))
                            _rr2['_type'] = 'reading'
                            _m = _rr2[_rr2['題目ID'].isin(q_ids_set)].copy()
                            if not _m.empty: _race_records.extend(_m.to_dict('records'))
                        # 拼單字
                        if not df_v.empty:
                            _rv2 = df_v.copy()
                            _rv2['題目ID'] = _rowmap(_rv2, lambda r: _race_qid(r, "V_"))
                            _rv2['_type'] = 'vocab'
                            _m = _rv2[_rv2['題目ID'].isin(q_ids_set)].copy()
                            if not _m.empty: _race_records.extend(_m.to_dict('records'))
                        # 閱讀單句
                        if not df_rm.empty:
                            _rrm2 = df_rm.copy()
                            _rrm2['題目ID'] = _rowmap(_rrm2, lambda r: _race_qid(r, "RM_"))
                            _rrm2['_type'] = 'reading_mcq'
                            _m = _rrm2[_rrm2['題目ID'].isin(q_ids_set)].copy()
                            if not _m.empty: _race_records.extend(_m.to_dict('records'))
                        # 聽力音標
                        if not df_lp.empty:
                            _rlp2 = df_lp.copy()
                            _rlp2['題目ID'] = _rowmap(_rlp2, _get_lp_qid)
                            _rlp2['_type'] = 'listen_phon'
                            _m = _rlp2[_rlp2['題目ID'].isin(q_ids_set)].copy()
                            if not _m.empty: _race_records.extend(_m.to_dict('records'))
                        # 聽力句子重組
                        if not df_ls.empty:
                            _rls2 = df_ls.copy()
                            _rls2['題目ID'] = _rowmap(_rls2, _get_ls_qid)
                            _rls2['_type'] = 'listen_sent'
                            _m = _rls2[_rls2['題目ID'].isin(q_ids_set)].copy()
                            if not _m.empty: _race_records.extend(_m.to_dict('records'))
                        if not _race_records:
                            st.error("找不到題目，請確認任務設定")
                        else:
                            _rr.shuffle(_race_records)
                            # 清除所有舊答題狀態
                            _keys_to_clear = [k for k in list(st.session_state.keys()) if
                                k.startswith("mcq_order_") or k.startswith("mcq_written_") or
                                k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or
                                k.startswith("vocab_used_") or k.startswith("rm_order_") or
                                k.startswith("audio_scored_") or k.startswith("vocab_tts_") or
                                k.startswith("ls_ans_") or k.startswith("ls_shuf_")]
                            for _rk in _keys_to_clear:
                                del st.session_state[_rk]
                            st.session_state.update({
                                "quiz_list":     _race_records,
                                "q_idx":         0,
                                "quiz_loaded":   True,
                                "answered_count": 0,
                                "current_task_name": task_id_key,
                                "practice_mode": False,
                                "race_mode":     True,
                                "race_start_time": __import__("time").time(),
                                "race_attempt":  st.session_state.get("race_attempt", 0) + 1,
                                "show_analysis": False,
                                "current_res":   "",
                                "ans": [], "used_history": [], "shuf": [],
                                "tts_student":   None,
                                "stt_text_shown": "",
                            })
                            st.rerun()
            else:
                with st.expander(f"{status_icon} {task_name}　{date_info}　共 {task_q_count} 題", expanded=False):
                    # 任務說明
                    task_desc_text = str(arow.get('任務說明') or '').strip()
                    if task_desc_text and task_desc_text not in ('nan', 'None', ''):
                        st.info(f"📋 {task_desc_text}")


                    if all_done and not st.session_state.get(f"_retry_started_{task_id_key}"):
                        st.success("🎉 此任務已全部完成！")

                        # 再次測驗按鈕 → 展開模式選擇
                        _retry_key = f"show_retry_opts_{_task_idx}"
                        if st.button("🔁 再次測驗", key=f"retry_task_{_task_idx}", use_container_width=True, type="primary"):
                            st.session_state[_retry_key] = True

                        if st.session_state.get(_retry_key):
                            st.markdown("**選擇答題方式：**")
                            if is_vocab_task:
                                _retry_opts = ["⚡ 快速答題", "⌨️ 多次打字練習", "🔊 多次撥放", "🏋️ 練習模式", "🎤 跟著唸和錄音", "🇨🇳 英選中"]
                            elif task_type in ("一般", "混合", ""):
                                _retry_opts = ["⚡ 快速答題", "⌨️ 多次打字練習", "🔊 多次撥放", "🏋️ 練習模式", "🎤 跟著唸和錄音"]
                            elif is_reading_task:   # V2.9.591
                                _retry_opts = ["⚡ 快速答題", "📼 全部錄完一起評分", "🏋️ 練習模式"]
                            else:
                                _retry_opts = ["⚡ 快速答題", "🏋️ 練習模式", "🎤 跟著唸和錄音"]
                            _retry_mode = st.radio(
                                "答題方式",
                                _retry_opts,
                                horizontal=False,
                                key=f"retry_mode_{_task_idx}",
                                format_func=(lambda o: _RD_MODE_LBL.get(o, o)) if is_reading_task else str
                            )
                            _rr_cols = st.columns(2)
                            retry_start = _rr_cols[0].number_input(
                                "從第幾題", min_value=1, max_value=task_q_count, value=1,
                                key=f"retry_start_{_task_idx}"
                            )
                            retry_end = _rr_cols[1].number_input(
                                "到第幾題（0=到最後）", min_value=0, max_value=task_q_count, value=0,
                                key=f"retry_end_{_task_idx}"
                            )
                            if _retry_mode == "⌨️ 多次打字練習":
                                _retry_typing_target = st.number_input("答對幾次才跳下題", min_value=1, max_value=10, value=3, key=f"retry_typing_target_{_task_idx}")
                            elif _retry_mode == "🔊 多次撥放":
                                _rp_cols2 = st.columns(2)
                                _retry_replay_per_q = _rp_cols2[0].number_input("每題撥放次數", min_value=1, max_value=20, value=5, key=f"retry_replay_per_q_{_task_idx}")
                                _retry_replay_loops = _rp_cols2[1].number_input("全部循環次數", min_value=1, max_value=10, value=2, key=f"retry_replay_loops_{_task_idx}")

                            _is_practice = (_retry_mode == "🏋️ 練習模式")
                            _is_quick    = (_retry_mode == "⚡ 快速答題")
                            _is_shadow   = (_retry_mode == "🎤 跟著唸和錄音")
                            _is_typing   = (_retry_mode == "⌨️ 多次打字練習")
                            _is_replay   = (_retry_mode == "🔊 多次撥放")
                            _is_ec       = (_retry_mode == "🇨🇳 英選中")
                            _is_rdbatch  = (_retry_mode == "📼 全部錄完一起評分")
                            _do_retry    = False
                            if st.button(f"🚀 開始{_RD_MODE_LBL.get(_retry_mode, _retry_mode) if is_reading_task else _retry_mode}", key=f"retry_go_{_task_idx}", type="primary", use_container_width=True):
                                _do_retry = True
                                st.session_state.pop(_retry_key, None)
                                st.session_state[f"_retry_started_{task_id_key}"] = True
                        else:
                            _do_retry, _is_practice, _is_quick, _is_shadow, _is_typing, _is_replay, _is_ec = False, False, False, False, False, False, False
                            retry_start, retry_end = 1, 0

                        if _do_retry:
                            _start_idx = max(0, int(retry_start) - 1)
                            _retry_end_val = st.session_state.get(f"retry_end_{_task_idx}", 0)
                            _retry_end_idx = (int(_retry_end_val) - 1) if _retry_end_val > 0 else None
                            _retry_typing_target_val = int(st.session_state.get(f"retry_typing_target_{_task_idx}", 3))
                            _retry_replay_per_q_val  = int(st.session_state.get(f"retry_replay_per_q_{_task_idx}", 5))
                            _retry_replay_loops_val  = int(st.session_state.get(f"retry_replay_loops_{_task_idx}", 2))
                            if is_reading_task:
                                df_r2 = df_r.copy()
                                if '題目ID' not in df_r2.columns:
                                    df_r2['題目ID'] = _qids(df_r2, "R_")
                                retry_r = df_r2[df_r2['題目ID'].isin(q_ids_set)].copy()
                                if not retry_r.empty:
                                    records = retry_r.to_dict('records')
                                    # 裁切結束題號（再次測驗）
                                    if _retry_end_idx is not None and _retry_end_idx >= 0:
                                        records = records[:_retry_end_idx + 1]
                                    for rec in records:
                                        rec['_type'] = 'reading'
                                    st.session_state.update({"rd_batch_mode": locals().get("_is_rdbatch", False), "rd_batch": {},
                                                             "rd_results": {}, "rd_summary": None})
                                    for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                        del st.session_state[_k]
                                    st.session_state.update({
                                        "quiz_list": records,
                                        "q_idx": min(_start_idx, len(records)-1),
                                        "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                        "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                        "typing_mode": _is_typing, "typing_target": _retry_typing_target_val,
                                        "replay_mode": _is_replay, "replay_per_q": _retry_replay_per_q_val, "replay_loops": _retry_replay_loops_val, "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                    })
                                    st.rerun()
                            else:
                                _all_dfs = []
                                df_q2 = pd.concat([df_q, df_mcq.assign(_type='mcq')], ignore_index=True) if not df_mcq.empty else df_q.copy()
                                df_q2['題目ID'] = _qids(df_q2)
                                df_q2 = df_q2.drop_duplicates(subset='題目ID', keep='last')
                                df_q2['題目ID'] = _qids(df_q2)
                                rq = df_q2[df_q2['題目ID'].isin(q_ids_set)].copy()
                                if not rq.empty: _all_dfs.append(rq)
                                if not df_v.empty:
                                    dv2 = df_v.copy()
                                    dv2['單元'] = dv2.get('單元', '拼單字')
                                    dv2['題目ID'] = _qids(dv2, "V_")
                                    rv = dv2[dv2['題目ID'].isin(q_ids_set)].copy()
                                    if not rv.empty:
                                        vocab_cfg_str2 = _vcfg_base(arow.get('單字設定', ''))
                                        vcfg2 = vocab_cfg_str2.split('|') if vocab_cfg_str2 else []
                                        rv['_type'] = 'vocab'
                                        rv['_vocab_mode']  = (vcfg2[0] if len(vcfg2)>0 else '自選').replace('學生自選','自選')
                                        rv['_vocab_timer'] = 0 if _is_typing else (int(vcfg2[1]) if len(vcfg2)>1 else 60)
                                        rv['_vocab_extra'] = int(vcfg2[2]) if len(vcfg2)>2 else 0
                                        _all_dfs.append(rv)
                                if not df_rm.empty:
                                    drm2 = df_rm.copy()
                                    drm2['題目ID'] = _qids(drm2, "RM_")
                                    rrm = drm2[drm2['題目ID'].isin(q_ids_set)].copy()
                                    if not rrm.empty:
                                        rrm['_type'] = 'reading_mcq'
                                        _all_dfs.append(rrm)
                                # 聽力音標
                                if not df_lp.empty:
                                    dlp2 = df_lp.copy()
                                    dlp2['題目ID'] = _rowmap(dlp2, _get_lp_qid)
                                    dlp2['_type']  = 'listen_phon'
                                    rlp = dlp2[dlp2['題目ID'].isin(q_ids_set)].copy()
                                    if not rlp.empty:
                                        import random as _rand_lp
                                        lp_recs = []
                                        for _, lp_row in rlp.iterrows():
                                            lp_d = lp_row.to_dict()
                                            distractors = _get_lp_distractors(df_lp, lp_row, n=3)
                                            opts = distractors + [lp_row.to_dict()]
                                            _rand_lp.shuffle(opts)
                                            opts = opts[:4]
                                            correct_idx = next((i for i, o in enumerate(opts) if o.get('KK符號') == lp_d.get('KK符號')), 0)
                                            lp_d['_lp_opts']        = opts
                                            lp_d['_lp_correct_opt'] = ["A","B","C","D"][correct_idx]
                                            lp_recs.append(lp_d)
                                        _all_dfs.append(pd.DataFrame(lp_recs))
                                # 聽力句子重組
                                if not df_ls.empty:
                                    dls2 = df_ls.copy()
                                    dls2['題目ID'] = _rowmap(dls2, _get_ls_qid)
                                    dls2['_type']  = 'listen_sent'
                                    rls = dls2[dls2['題目ID'].isin(q_ids_set)].copy()
                                    if not rls.empty:
                                        rls['_ls_words'] = rls['聽力重組英文答案'].apply(_ls_split_words)
                                        _all_dfs.append(rls)
                                # 純單字任務
                                if is_vocab_task and not df_v.empty:
                                    dv_r = df_v.copy()
                                    dv_r['題目ID'] = _qids(dv_r, "V_")
                                    rv_r = dv_r[dv_r['題目ID'].isin(q_ids_set)].copy()
                                    if not rv_r.empty:
                                        vocab_cfg_str3 = _vcfg_base(arow.get('單字設定', ''))
                                        vcfg3 = vocab_cfg_str3.split('|') if vocab_cfg_str3 else []
                                        rv_r['_type']        = 'vocab'
                                        rv_r['_vocab_mode']  = (vcfg3[0] if len(vcfg3)>0 else '自選').replace('學生自選','自選')
                                        rv_r['_vocab_timer'] = 0 if _is_typing else (int(vcfg3[1]) if len(vcfg3)>1 else 60)
                                        rv_r['_vocab_extra'] = int(vcfg3[2]) if len(vcfg3)>2 else 0
                                        _all_dfs.append(rv_r)
                                # 純聽力音標任務
                                if is_lp_task and not df_lp.empty:
                                    dlp_r = df_lp.copy()
                                    dlp_r['題目ID'] = _rowmap(dlp_r, _get_lp_qid)
                                    rlp_r = dlp_r[dlp_r['題目ID'].isin(q_ids_set)].copy()
                                    if not rlp_r.empty:
                                        import random as _rand_lp_r
                                        lp_recs_r = []
                                        for _, lp_row_r in rlp_r.iterrows():
                                            lp_d_r = lp_row_r.to_dict()
                                            dist_r  = _get_lp_distractors(df_lp, lp_row_r, n=3)
                                            opts_r  = dist_r + [lp_row_r.to_dict()]
                                            _rand_lp_r.shuffle(opts_r)
                                            opts_r  = opts_r[:4]
                                            cidx_r  = next((i for i, o in enumerate(opts_r) if o.get('KK符號') == lp_d_r.get('KK符號')), 0)
                                            lp_d_r['_lp_opts']        = opts_r
                                            lp_d_r['_lp_correct_opt'] = ["A","B","C","D"][cidx_r]
                                            lp_d_r['_type']           = 'listen_phon'
                                            lp_recs_r.append(lp_d_r)
                                        _all_dfs.append(pd.DataFrame(lp_recs_r))
                                if _all_dfs:
                                    retry_all = pd.concat(_all_dfs, ignore_index=True)
                                    records   = retry_all.to_dict('records')
                                    # 裁切結束題號（再次測驗）
                                    if _retry_end_idx is not None and _retry_end_idx >= 0:
                                        records = records[:_retry_end_idx + 1]
                                    for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                        del st.session_state[_k]
                                    st.session_state.update({
                                        "quiz_list": records,
                                        "q_idx": min(_start_idx, len(records)-1),
                                        "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                        "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                        "typing_mode": _is_typing, "typing_target": _retry_typing_target_val,
                                        "replay_mode": _is_replay, "replay_per_q": _retry_replay_per_q_val, "replay_loops": _retry_replay_loops_val, "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                    })
                                    st.rerun()
                                else:
                                    st.error(f"❌ 找不到任務題目，請重新整理頁面再試。（q_ids_set 共 {len(q_ids_set)} 題）")
                    else:
                        task_content = str(arow.get('內容', ''))
                        parts        = [p.strip() for p in task_content.split('|')]
                        can_preload  = len(parts) == 5
                        remaining    = task_q_count - done_cnt

                        # 三個選項（含練習模式）- 競賽任務不顯示
                        # 模式選項 - 競賽任務不顯示
                        _mode = "⚡ 快速答題"  # default
                        _start_from = 1
                        if not is_race_task:
                            _shadow_ok = is_vocab_task or task_type in ("一般", "混合", "")
                            if is_vocab_task:
                                _mode_opts = ["⚡ 快速答題", "⏩ 快速作答-接續上一次作答", "⌨️ 多次打字練習", "🔊 多次撥放", "🏋️ 練習模式", "🎤 跟著唸和錄音", "🇨🇳 英選中"]
                            elif is_reading_task:   # V2.9.591：朗讀任務
                                _mode_opts = ["⚡ 快速答題", "⏩ 快速作答-接續上一次作答", "📼 全部錄完一起評分", "🏋️ 練習模式"]
                            elif task_type in ("一般", "混合", ""):
                                _mode_opts = ["⚡ 快速答題", "⏩ 快速作答-接續上一次作答", "⌨️ 多次打字練習", "🔊 多次撥放", "🏋️ 練習模式", "🎤 跟著唸和錄音"]
                            else:
                                _mode_opts = ["⚡ 快速答題", "⏩ 快速作答-接續上一次作答", "🏋️ 練習模式"]
                                if _shadow_ok:
                                    _mode_opts.append("🎤 跟著唸和錄音")
                            _mode = st.radio(
                                "練習方式",
                                _mode_opts,
                                horizontal=True,
                                key=f"start_mode_{_task_idx}",
                                format_func=(lambda o: _RD_MODE_LBL.get(o, o)) if is_reading_task else str
                            )
                            if _mode == "⏩ 快速作答-接續上一次作答":
                                st.caption("⏩ 自動從這個任務上次最後作答的下一題開始（" + ("每題評分" if is_reading_task else "快速答題") + "方式），不用記題號")
                            if _mode in ("🏋️ 練習模式", "⚡ 快速答題", "🎤 跟著唸和錄音", "⌨️ 多次打字練習", "🔊 多次撥放", "🇨🇳 英選中", "📼 全部錄完一起評分"):
                                _range_cols = st.columns(2)
                                _start_from = _range_cols[0].number_input(
                                    "從第幾題",
                                    min_value=1, max_value=task_q_count, value=1,
                                    key=f"start_from_{_task_idx}"
                                )
                                _end_from = _range_cols[1].number_input(
                                    "到第幾題（0 = 到最後）",
                                    min_value=0, max_value=task_q_count, value=0,
                                    key=f"end_from_{_task_idx}"
                                )
                                if _mode == "🏋️ 練習模式":
                                    st.caption("🏋️ 練習模式：可回上一題，作答紀錄標記為「練習」不列入正式記錄")
                                elif _mode == "⚡ 快速答題" and is_reading_task:
                                    st.caption("🎤 每題評分：錄完立刻顯示分數和 AI 聽到的內容，再選下一題或重錄；結束後列出全部結果")
                                elif _mode == "📼 全部錄完一起評分":
                                    st.caption("📼 全部錄完一起評分：每題只錄音不評分，最後一次評分，列出每題分數和 AI 聽到的內容")
                                elif _mode == "⚡ 快速答題":
                                    st.caption("⚡ 快速答題：答完立即顯示對錯，自動跳下一題")
                                elif _mode == "🎤 跟著唸和錄音":
                                    st.caption("🎤 跟著唸和錄音：播放英文 TTS，可自行錄音練習，無需作答")
                                elif _mode == "🇨🇳 英選中":
                                    st.caption("🇨🇳 英選中：顯示英文單字，選出正確的中文意思")
                                elif _mode == "⌨️ 多次打字練習":
                                    _typing_target = st.number_input("答對幾次才跳下題", min_value=1, max_value=10, value=3, key=f"typing_target_{_task_idx}")
                                    st.caption(f"⌨️ 多次打字練習：需連續答對 {_typing_target} 次才進下一題，答錯繼續練習")
                                elif _mode == "🔊 多次撥放":
                                    _replay_per_q  = st.number_input("每題撥放次數", min_value=1, max_value=20, value=5, key=f"replay_per_q_{_task_idx}")
                                    _replay_loops  = st.number_input("全部循環次數", min_value=1, max_value=10, value=2, key=f"replay_loops_{_task_idx}")
                                    st.caption(f"🔊 多次撥放：每題男聲撥放 {_replay_per_q} 次後自動跳下題，全部循環 {_replay_loops} 次")

                        # 競賽模式任務：只顯示競賽按鈕，不顯示一般模式選項
                        pending_ids    = set()  # 預設空，按鈕按下才賦值
                        _start_idx_fwd = 0
                        if is_race_task:
                            _is_practice = False
                            btn_key = f"start_task_{_task_idx}_{task_name[:20]}"
                            if st.button("🏆 開始競賽", key=btn_key, type="primary", use_container_width=True):
                                pending_ids    = q_ids_set
                                _start_idx_fwd = 0
                                import random as _rr; _rr.shuffle(list(pending_ids))  # noqa
                        else:
                            _is_practice  = (_mode == "🏋️ 練習模式")
                            _is_quick     = (_mode in ("⚡ 快速答題", "⏩ 快速作答-接續上一次作答"))
                            _is_shadow    = (_mode == "🎤 跟著唸和錄音")
                            _is_typing    = (_mode == "⌨️ 多次打字練習")
                            _is_replay    = (_mode == "🔊 多次撥放")
                            _is_ec        = (_mode == "🇨🇳 英選中")
                            _typing_target_val = st.session_state.get(f"typing_target_{_task_idx}", 3) if _is_typing else 3
                            _replay_per_q_val  = st.session_state.get(f"replay_per_q_{_task_idx}", 5) if _is_replay else 5
                            _replay_loops_val  = st.session_state.get(f"replay_loops_{_task_idx}", 2) if _is_replay else 2
                            _end_from_val = st.session_state.get(f"end_from_{_task_idx}", 0)
                            _range_suffix = f" 第{_start_from}～{_end_from_val}題" if _end_from_val > 0 else f" 從第{_start_from}題"
                            btn_key = f"start_task_{_task_idx}_{task_name[:20]}"
                            label   = (f"🏋️ 練習模式{_range_suffix}" if _is_practice else \
                                      (f"⚡ 快速答題{_range_suffix}" if _is_quick else \
                                      (f"🎤 跟著唸和錄音{_range_suffix}" if _is_shadow else \
                                      (f"⌨️ 多次打字練習{_range_suffix}" if _is_typing else \
                                      (f"🔊 多次撥放{_range_suffix}" if _is_replay else \
                                      (f"🇨🇳 英選中{_range_suffix}" if _is_ec else \
                                       f"⚡ 快速答題{_range_suffix}"))))))
                            if _mode == "⏩ 快速作答-接續上一次作答":
                                label = "⏩ 快速作答-接續上一次作答"
                            _is_rdbatch = (_mode == "📼 全部錄完一起評分")
                            if is_reading_task:
                                if _is_rdbatch:
                                    label = f"📼 全部錄完一起評分{_range_suffix}"
                                elif _mode in _RD_MODE_LBL:
                                    label = _RD_MODE_LBL[_mode] + ("" if _mode == "⏩ 快速作答-接續上一次作答" else _range_suffix)
                            if st.button(f"🚀 {label}", key=btn_key, type="primary", use_container_width=True):
                                _start_idx_fwd = max(0, int(_start_from) - 1)
                                _end_idx_fwd   = (int(_end_from_val) - 1) if _end_from_val > 0 else None
                                pending_ids = q_ids_set
                                # V2.9.550：接續上一次作答 → 記下上次最後作答的題目，載入後跳到下一題
                                st.session_state.pop("_resume_after_qid", None)
                                st.session_state.pop("_resume_seed_start", None)  # V2.9.624
                                if _mode == "⏩ 快速作答-接續上一次作答":
                                    _lq, _ls = _last_task_attempt(user_name, task_id_key)  # V2.9.624
                                    st.session_state["_resume_after_qid"] = _lq or _last_task_qid(user_name, task_id_key) or "-"
                                    st.session_state["_resume_seed_start"] = _ls

                            if not hasattr(st.session_state, "_is_practice_defined"):
                                _is_practice = _is_practice if "_is_practice" in dir() else False

                            if pending_ids:  # 按鈕按下才載入
                              if is_reading_task:
                                  df_r2 = df_r.copy()
                                  if '題目ID' not in df_r2.columns:
                                      df_r2['題目ID'] = _qids(df_r2, "R_")
                                  pending = df_r2[df_r2['題目ID'].isin(pending_ids)].copy()
                                  if not pending.empty:
                                      records = pending.to_dict('records')
                                      # 裁切結束題號
                                      _end_idx_local = locals().get('_end_idx_fwd', None)
                                      if _end_idx_local is not None and _end_idx_local >= 0:
                                          records = records[:_end_idx_local + 1]
                                      for r in records:
                                          r['_type'] = 'reading'
                                      st.session_state.update({"rd_batch_mode": locals().get("_is_rdbatch", False), "rd_batch": {},
                                                               "rd_results": {}, "rd_summary": None})
                                      # 清除所有舊的字母池，避免題目字母錯誤
                                      for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                          del st.session_state[_k]
                                      st.session_state.update({
                                          "quiz_list": records,
                                          "q_idx": min(_start_idx_fwd, len(records)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                          "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                              "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                              "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                      })
                                      st.rerun()
  
                              elif is_vocab_task:
                                  # 純單字任務
                                  df_v2 = df_v.copy() if not df_v.empty else pd.DataFrame()
                                  if not df_v2.empty and '題目ID' not in df_v2.columns:
                                      df_v2['題目ID'] = _qids(df_v2, "V_")
                                  pending = df_v2[df_v2['題目ID'].isin(
                                      {q for q in pending_ids if q.startswith('V_')} |
                                      {f"V_{q}" for q in pending_ids if not any(q.startswith(p) for p in ('V_','R_','RM_','LP_','LS_'))}
                                  )].copy() if not df_v2.empty else pd.DataFrame()
                                  if not pending.empty:
                                      vocab_cfg_str = _vcfg_base(arow.get('單字設定', ''))
                                      vcfg = vocab_cfg_str.split('|') if vocab_cfg_str else []
                                      v_mode_t  = vcfg[0] if len(vcfg) > 0 else '自選'
                                      if v_mode_t == '學生自選':
                                          v_mode_t = '自選'
                                      v_timer_t = int(vcfg[1]) if len(vcfg) > 1 else 60
                                      v_extra_t = int(vcfg[2]) if len(vcfg) > 2 else 0
                                      records = pending.to_dict('records')
                                      # 裁切結束題號
                                      _end_idx_local = locals().get('_end_idx_fwd', None)
                                      if _end_idx_local is not None and _end_idx_local >= 0:
                                          records = records[:_end_idx_local + 1]
                                      for rec in records:
                                          rec['_type']        = 'vocab'
                                          rec['_vocab_mode']  = v_mode_t
                                          rec['_vocab_timer'] = 0 if _is_typing else v_timer_t
                                          rec['_vocab_extra'] = v_extra_t
                                      # 清除所有舊的字母池，避免題目字母錯誤
                                      for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                          del st.session_state[_k]
                                      st.session_state.update({
                                          "quiz_list": records,
                                          "q_idx": min(_start_idx_fwd, len(records)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                          "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                          "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                          "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                      })
                                      st.rerun()
  
                              elif is_rm_task:
                                  df_rm2 = df_rm.copy() if not df_rm.empty else pd.DataFrame()
                                  if not df_rm2.empty and '題目ID' not in df_rm2.columns:
                                      df_rm2['題目ID'] = _qids(df_rm2, "RM_")
                                  pending = df_rm2[df_rm2['題目ID'].isin(pending_ids)].copy() if not df_rm2.empty else pd.DataFrame()
                                  if not pending.empty:
                                      records = pending.to_dict('records')
                                      # 裁切結束題號
                                      _end_idx_local = locals().get('_end_idx_fwd', None)
                                      if _end_idx_local is not None and _end_idx_local >= 0:
                                          records = records[:_end_idx_local + 1]
                                      for rec in records:
                                          rec['_type'] = 'reading_mcq'
                                      # 清除所有舊的字母池，避免題目字母錯誤
                                      for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                          del st.session_state[_k]
                                      st.session_state.update({
                                          "quiz_list": records,
                                          "q_idx": min(_start_idx_fwd, len(records)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                          "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                              "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                              "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                      })
                                      st.rerun()
  
                              elif is_lp_task:
                                  if not df_lp.empty:
                                      dlp2 = df_lp.copy()
                                      dlp2['題目ID'] = _rowmap(dlp2, _get_lp_qid)
                                      pending_lp = dlp2[dlp2['題目ID'].isin(pending_ids)].copy()
                                      if not pending_lp.empty:
                                          import random as _rand_lp2
                                          lp_recs2 = []
                                          for _, lp_row in pending_lp.iterrows():
                                              lp_d = lp_row.to_dict()
                                              distractors = _get_lp_distractors(df_lp, lp_row, n=3)
                                              opts = distractors + [lp_row.to_dict()]
                                              _rand_lp2.shuffle(opts)
                                              opts = opts[:4]
                                              correct_idx = next((i for i, o in enumerate(opts) if o.get('KK符號') == lp_d.get('KK符號')), 0)
                                              lp_d['_lp_opts']        = opts
                                              lp_d['_lp_correct_opt'] = ["A","B","C","D"][correct_idx]
                                              lp_d['_type']           = 'listen_phon'
                                              lp_recs2.append(lp_d)
                                          import random as _rand_lp_final
                                          _rand_lp_final.shuffle(lp_recs2)
                                          records = lp_recs2
                                          # 預載第一題音檔
                                          if records:
                                              _f1 = records[min(_start_idx_fwd, len(records)-1)]
                                              _f1_num = str(_f1.get('總編號','')).strip()
                                              _f1_sym = str(_f1.get('KK符號','')).strip()
                                              _f1_qid = _f1.get('題目ID','')
                                              try:
                                                  _f1_fkey = f"{int(_f1_num):02d}-{_f1_sym}".lower()
                                              except:
                                                  _f1_fkey = f"{_f1_num}-{_f1_sym}".lower()
                                              _f1_cache = f"lp_audio_{min(_start_idx_fwd, len(records)-1)}_{_f1_qid}"
                                              if not st.session_state.get(_f1_cache):
                                                  try:
                                                      import requests as _req_f1, base64 as _b64_f1
                                                      _f1_idx = load_audio_file_index()
                                                      _f1_fid = _f1_idx.get(_f1_fkey, "")
                                                      if _f1_fid:
                                                          _f1_r = _req_f1.get(get_audio_url(_f1_fid), timeout=8)
                                                          if _f1_r.status_code == 200:
                                                              st.session_state[_f1_cache] = _b64_f1.b64encode(_f1_r.content).decode()
                                                  except:
                                                      pass
                                          for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_")]:
                                              del st.session_state[_k]
                                          st.session_state.update({
                                              "quiz_list": records,
                                              "q_idx": min(_start_idx_fwd, len(records)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                              "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                                  "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                                  "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                          })
                                          st.rerun()
                                      else:
                                          st.error("❌ 找不到任務題目（已全部完成或題目不存在）")
  
                              elif is_ls_task:
                                  if not df_ls.empty:
                                      dls_t = df_ls.copy()
                                      dls_t['題目ID'] = _rowmap(dls_t, _get_ls_qid)
                                      dls_t['_type']  = 'listen_sent'
                                      pending_ls = dls_t[dls_t['題目ID'].isin(pending_ids)].copy()
                                      if not pending_ls.empty:
                                          pending_ls['_ls_words'] = pending_ls['聽力重組英文答案'].apply(_ls_split_words)
                                          records = pending_ls.to_dict('records')
                                          # 裁切結束題號
                                          _end_idx_local = locals().get('_end_idx_fwd', None)
                                          if _end_idx_local is not None and _end_idx_local >= 0:
                                              records = records[:_end_idx_local + 1]
                                          for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("ls_ans_") or k.startswith("ls_used_") or k.startswith("ls_shuf_")]:
                                              del st.session_state[_k]
                                          st.session_state.update({
                                              "quiz_list": records,
                                              "q_idx": min(_start_idx_fwd, len(records)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                              "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                                  "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                                  "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                          })
                                          st.rerun()
  
                              elif is_mixed_task:
                                  df_q, df_s, df_mcq = _core_for_ids(pending_ids)  # V2.9.615：不再每次開始任務都重新下載整個題庫
                                  df_q2 = pd.concat([df_q, df_mcq.assign(_type='mcq')], ignore_index=True) if not df_mcq.empty else df_q.copy()
                                  df_q2['題目ID'] = _qids(df_q2)
                                  df_q2 = df_q2.drop_duplicates(subset='題目ID', keep='last')
                                  df_q2['題目ID'] = _qids(df_q2)
                                  df_r2 = df_r.copy() if not df_r.empty else pd.DataFrame()
                                  if not df_r2.empty and '題目ID' not in df_r2.columns:
                                      df_r2['題目ID'] = _qids(df_r2, "R_")
                                  df_v2 = df_v.copy() if not df_v.empty else pd.DataFrame()
                                  if not df_v2.empty and '題目ID' not in df_v2.columns:
                                      df_v2['題目ID'] = _qids(df_v2, "V_")
                                  df_rm2 = df_rm.copy() if not df_rm.empty else pd.DataFrame()
                                  if not df_rm2.empty and '題目ID' not in df_rm2.columns:
                                      df_rm2['題目ID'] = _qids(df_rm2, "RM_")
                                  # 各題型只用對應格式比對（避免重複）
                                  _raw_v   = {q for q in pending_ids if q.startswith('V_')}
                                  _raw_r   = {q for q in pending_ids if q.startswith('R_') and not q.startswith('RM_')}
                                  _raw_rm  = {q for q in pending_ids if q.startswith('RM_')}
                                  _raw_lp  = {q for q in pending_ids if q.startswith('LP_')}
                                  _raw_ls  = {q for q in pending_ids if q.startswith('LS_')}
                                  _raw_q   = {q for q in pending_ids if not any(q.startswith(p) for p in ('V_','R_','RM_','LP_','LS_'))}
                                  # V_ 的無前綴版本不給 _q 使用
                                  _v_bare  = {q[2:] for q in _raw_v}  # V_xxx → xxx
                                  _q_ids   = _raw_q - _v_bare  # 排除拼單字的無前綴版本
                                  _v_ids   = _raw_v | {f"V_{q}" for q in _raw_q & _v_bare}
                                  _r_ids   = _raw_r | {f"R_{q}" for q in _raw_q if not q.startswith('R_')}
                                  _rm_ids  = _raw_rm | {f"RM_{q}" for q in _raw_q if not q.startswith('RM_')}
                                  pending_q  = df_q2[df_q2['題目ID'].isin(_q_ids)].copy()
                                  pending_r  = df_r2[df_r2['題目ID'].isin(_r_ids)].copy() if not df_r2.empty else pd.DataFrame()
                                  pending_v  = df_v2[df_v2['題目ID'].isin(_v_ids)].copy() if not df_v2.empty else pd.DataFrame()
                                  pending_rm = df_rm2[df_rm2['題目ID'].isin(_rm_ids)].copy() if not df_rm2.empty else pd.DataFrame()
                                  if not pending_r.empty:
                                      pending_r['_type'] = 'reading'
                                  if not pending_rm.empty:
                                      pending_rm['_type'] = 'reading_mcq'
                                  if not pending_v.empty:
                                      vocab_cfg_str = _vcfg_base(arow.get('單字設定', ''))
                                      vcfg = vocab_cfg_str.split('|') if vocab_cfg_str else []
                                      v_mode_mixed = vcfg[0] if len(vcfg) > 0 else '自選'
                                      if v_mode_mixed == '學生自選':
                                          v_mode_mixed = '自選'
                                      pending_v['_type']        = 'vocab'
                                      pending_v['_vocab_mode']  = v_mode_mixed
                                      pending_v['_vocab_timer'] = 0 if _is_typing else (int(vcfg[1]) if len(vcfg) > 1 else 60)
                                      pending_v['_vocab_extra'] = int(vcfg[2]) if len(vcfg) > 2 else 0
                                  # 聽力音標（混合任務）
                                  pending_lp_m = pd.DataFrame()
                                  if not df_lp.empty:
                                      dlp_m = df_lp.copy()
                                      dlp_m['題目ID'] = _rowmap(dlp_m, _get_lp_qid)
                                      _plp = dlp_m[dlp_m['題目ID'].isin(pending_ids)].copy()
                                      if not _plp.empty:
                                          import random as _rand_lpm
                                          _lp_recs_m = []
                                          for _, _lr in _plp.iterrows():
                                              _ld = _lr.to_dict()
                                              _dis = _get_lp_distractors(df_lp, _lr, n=3)
                                              _opts = _dis + [_lr.to_dict()]
                                              _rand_lpm.shuffle(_opts)
                                              _opts = _opts[:4]
                                              _ci = next((i for i, o in enumerate(_opts) if o.get('KK符號') == _ld.get('KK符號')), 0)
                                              _ld['_lp_opts'] = _opts
                                              _ld['_lp_correct_opt'] = ["A","B","C","D"][_ci]
                                              _ld['_type'] = 'listen_phon'
                                              _lp_recs_m.append(_ld)
                                          pending_lp_m = pd.DataFrame(_lp_recs_m)
                                  # 聽力句子重組（混合任務）
                                  pending_ls_m = pd.DataFrame()
                                  if not df_ls.empty:
                                      dls_m = df_ls.copy()
                                      dls_m['題目ID'] = _rowmap(dls_m, _get_ls_qid)
                                      dls_m['_type'] = 'listen_sent'
                                      _pls = dls_m[dls_m['題目ID'].isin(pending_ids)].copy()
                                      if not _pls.empty:
                                          _pls['_ls_words'] = _pls['聽力重組英文答案'].apply(_ls_split_words)
                                          pending_ls_m = _pls
                                  pending = pd.concat([pending_q, pending_r, pending_v, pending_rm, pending_lp_m, pending_ls_m], ignore_index=True)
                                  if not pending.empty:
                                      # 清除所有舊的字母池
                                      for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                          del st.session_state[_k]
                                      st.session_state.update({
                                          "quiz_list": pending.to_dict('records'),
                                          "q_idx": min(_start_idx_fwd, len(pending)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                          "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                              "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                              "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                      })
                                      st.rerun()
  
                              elif (can_preload or q_ids_all) and pending_ids:
                                  # 直接從 df_q 取出未完成題目載入（優先用題目ID清單）
                                df_q, df_s, df_mcq = _core_for_ids(pending_ids)  # V2.9.615：不再每次開始任務都重新下載整個題庫
                                df_q2 = pd.concat([df_q, df_mcq.assign(_type='mcq')], ignore_index=True) if not df_mcq.empty else df_q.copy()
                                df_q2['題目ID'] = _qids(df_q2)
                                df_q2 = df_q2.drop_duplicates(subset='題目ID', keep='last')
                                df_q2['題目ID'] = _qids(df_q2)
                                pending_q = df_q2[df_q2['題目ID'].isin(pending_ids)].copy()
                                if pending_q.empty and pending_ids:
                                    # ID 比對失敗：顯示診斷資訊
                                    _sample_q = list(q_ids_set)[:2]
                                    _sample_df = df_q2['題目ID'].tolist()[:2]
                                    st.error(f"❌ 題目載入失敗。任務ID範例：{_sample_q}　資料庫ID範例：{_sample_df}")
                                if not pending_q.empty:
                                    # 依句編號排序（不隨機）
                                    if '句編號' in pending_q.columns:
                                        pending_q['_sn'] = pd.to_numeric(pending_q['句編號'], errors='coerce').fillna(0)
                                        pending_q = pending_q.sort_values('_sn').drop(columns=['_sn'])
                                    records = pending_q.to_dict('records')
                                    # 裁切結束題號
                                    _end_idx_local = locals().get('_end_idx_fwd', None)
                                    if _end_idx_local is not None and _end_idx_local >= 0:
                                        records = records[:_end_idx_local + 1]
                                    for _k in [k for k in list(st.session_state.keys()) if k.startswith("vocab_pool_") or k.startswith("vocab_ans_") or k.startswith("vocab_used_") or k.startswith("mcq_order_") or k.startswith("rm_order_") or k.startswith("mcq_written_")]:
                                        del st.session_state[_k]
                                    st.session_state.update({
                                        "quiz_list": records,
                                        "q_idx": min(_start_idx_fwd, len(records)-1), "quiz_loaded": True, "answered_count": 0, "_timers_cleared": False, "current_task_name": task_id_key, "practice_mode": _is_practice, "quick_mode": locals().get("_is_quick", False), "shadow_mode": locals().get("_is_shadow", False), "race_mode": is_race_task if "is_race_task" in dir() else False, "race_start_time": __import__("time").time() if (is_race_task if "is_race_task" in dir() else False) else None,
                                        "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
                                        "typing_mode": locals().get("_is_typing", False), "typing_target": locals().get("_typing_target_val", 3),
                                        "replay_mode": locals().get("_is_replay", False), "replay_per_q": locals().get("_replay_per_q_val", 5), "replay_loops": locals().get("_replay_loops_val", 2), "replay_loop_done": 0, "ec_mode": locals().get("_is_ec", False),
                                    })
                                    st.rerun()
                                else:
                                    st.error(f"❌ 找不到任務題目（已全部完成或題目不存在）")


        st.divider()

    else:
        st.info("目前沒有指派任務。")
        with st.expander("🔍 任務篩選除錯（點開查看）", expanded=False):
            for d in debug_info:
                st.caption(d)
            if not debug_info:
                st.caption("assignments 資料表為空或無法讀取")

    # 除錯：讓管理員看到原始 assignments 資料
    if not df_a.empty and is_admin(st.session_state.group_id):
        with st.expander("🔍 除錯：assignments 原始資料（僅管理員可見）", expanded=False):
            st.dataframe(df_a, use_container_width=True)
            st.write(f"今日：{today_dt} | 學生：{user_name} | 共 {len(my_tasks)} 個有效任務")

    # ══════════════════════════════════════════════════════════════════════
    # 原本的自由練習區（盒子 C）- 前三個 tab 暫時隱藏
    # ══════════════════════════════════════════════════════════════════════

    st.subheader("📖 復習模式")

    user_name = st.session_state.user_name

    rv_filter = st.radio("篩選方式", ["📋 依任務", "⚙️ 依範圍"], horizontal=True, key="rv_filter")
    rv_q_ids     = None
    rv_task_id   = None  # 任務編號，用來篩選 logs

    if rv_filter == "📋 依任務":
        if not df_a.empty and '任務名稱' in df_a.columns:
            import re as _re_rv
            user_group = st.session_state.group_id
            df_a_rv = df_a[df_a.get('狀態', pd.Series(dtype=str)).fillna('') != '已刪除'].copy()
            # 只顯示新格式任務
            df_a_rv = df_a_rv[df_a_rv['任務名稱'].apply(
                lambda n: bool(_re_rv.search(r'\[T\d+\]', str(n)))
            )]
            if '對象班級' in df_a_rv.columns:
                df_a_rv = df_a_rv[df_a_rv['對象班級'].apply(
                    lambda v: user_group in [g.strip() for g in str(v).split(',')]
                )]
            _rv_tt      = dict(zip(df_a_rv['任務名稱'], df_a_rv['類型'])) if '類型' in df_a_rv.columns else {}
            task_opts   = ["（請選擇任務）"] + sorted(df_a_rv['任務名稱'].tolist(), key=lambda n: _task_sort_key(n, _rv_tt.get(n, '')))   # V2.9.628
            sel_rv_task = st.selectbox("選擇任務", task_opts, key="rv_task")
            if sel_rv_task != "（請選擇任務）":
                task_row = df_a_rv[df_a_rv['任務名稱'] == sel_rv_task].iloc[0]
                ids_str  = str(task_row.get('題目ID清單', '') or '')
                rv_q_ids   = set([q.strip() for q in ids_str.split(',') if q.strip() and q.strip() != 'nan'])
                rv_task_id = str(task_row.get('任務編號', '') or '')
                # 若任務編號欄位空白，從任務名稱提取
                if not rv_task_id:
                    import re as _re_rvtid
                    _m3 = _re_rvtid.search(r'\[T(\d+)\]', sel_rv_task)
                    if _m3:
                        rv_task_id = 'T' + _m3.group(1)
                st.info(f"📋 共 {len(rv_q_ids)} 題")
        else:
            st.info("目前沒有指派任務。")

    else:
        rc1 = st.columns(4)
        # 合併所有題庫的版本/年度/冊/課選項
        _df_all_q = pd.concat([df for df in [df_q, df_mcq, df_r, df_v, df_rm] if not df.empty and '版本' in df.columns], ignore_index=True)
        rv_v_opts = sorted(_df_all_q['版本'].unique().tolist()) if not _df_all_q.empty else []
        rv_v = rc1[0].selectbox("版本", rv_v_opts, key="rv_v") if rv_v_opts else None
        _rv_v_src = _df_all_q[_df_all_q['版本'] == rv_v] if rv_v else pd.DataFrame()
        rv_y_opts = sorted(_rv_v_src['年度'].unique().tolist()) if not _rv_v_src.empty else []
        rv_y = rc1[1].selectbox("年度", rv_y_opts, key="rv_y") if rv_y_opts else None
        _rv_y_src = _rv_v_src[_rv_v_src['年度'] == rv_y] if rv_y else pd.DataFrame()
        rv_b_opts = sorted(_rv_y_src['冊編號'].unique().tolist()) if not _rv_y_src.empty else []
        rv_b = rc1[2].selectbox("冊別", rv_b_opts, key="rv_b") if rv_b_opts else None
        _rv_b_src = _rv_y_src[_rv_y_src['冊編號'] == rv_b] if rv_b else pd.DataFrame()
        rv_l_opts = sorted(_rv_b_src['課編號'].unique().tolist()) if not _rv_b_src.empty else []
        rv_l = rc1[3].selectbox("課次", rv_l_opts, key="rv_l") if rv_l_opts else None
        rv_u = None  # 依範圍模式不用單元篩選

    rv_scope = st.radio("顯示範圍", ["📚 全部題目", "✏️ 已經答題", "❌ 只看錯題", "❓ 只看未作答", "🔄 複習次數少的優先"], horizontal=True, key="rv_scope")

    if st.button("📖 開始復習", type="primary", use_container_width=True, key="rv_start"):
        try:
            my_logs = _load_my_logs(user_name).copy()  # V2.9.549：只讀自己的紀錄
            if not my_logs.empty:
                # 不用任務名稱篩選，改用題目ID比對
                # （因為舊版 logs 沒有寫入任務名稱）
                if rv_filter == "📋 依任務" and rv_q_ids and '題目ID' in my_logs.columns:
                    my_logs = my_logs[
                        my_logs['題目ID'].isin(rv_q_ids) |
                        my_logs['任務名稱'].fillna('').eq(rv_task_id)
                    ]
            else:
                my_logs = pd.DataFrame()
        except:
            my_logs = _load_my_logs(user_name).copy()

        def _get_qid(r, prefix=""):
            return f"{prefix}{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}"

        def _match_ids(df_src, id_set, prefix="", extra_prefix="V_"):
            """同時比對有無前綴的題目ID"""
            d = df_src.copy()
            d['_qid']  = _rowmap(d, lambda r: _get_qid(r, prefix))
            d['_qidv'] = _rowmap(d, lambda r: _get_qid(r, extra_prefix))
            matched = d[d['_qid'].isin(id_set) | d['_qidv'].isin(id_set)].copy()
            if not matched.empty:
                matched['題目ID'] = _rowmap(matched, lambda r: r['_qidv'] if r['_qidv'] in id_set else r['_qid'])
            matched = matched.drop(columns=['_qid','_qidv'], errors='ignore')
            return matched

        all_items = []

        if rv_filter == "📋 依任務" and rv_q_ids:
            # 先從各題庫比對
            if not df_q.empty:
                matched = _match_ids(df_q, rv_q_ids)
                if not matched.empty:
                    all_items.append(matched)
            if not df_mcq.empty:
                matched_m = _match_ids(df_mcq, rv_q_ids)
                # 若比對數量不足，嘗試用單元+課編號+句編號做模糊比對
                if len(matched_m) < len(rv_q_ids) * 0.5:
                    _rv_short = set()
                    for _tid in rv_q_ids:
                        _parts = _tid.split('_')
                        if len(_parts) >= 3:
                            _rv_short.add('_'.join(_parts[-3:]))
                    _mcq2 = df_mcq.copy()
                    _mcq2['_short_id'] = _rowmap(_mcq2, lambda r: f"{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")
                    _fallback = _mcq2[_mcq2['_short_id'].isin(_rv_short)].copy()
                    if len(_fallback) > len(matched_m):
                        _sample_tid = list(rv_q_ids)[0]
                        _parts0 = _sample_tid.split('_')
                        _ver0 = _parts0[0] if _parts0 else ''
                        _yr0  = _parts0[1] if len(_parts0) > 1 else ''
                        _bk0  = _parts0[2] if len(_parts0) > 2 else ''
                        _fallback['題目ID'] = _rowmap(_fallback, lambda r: f"{_ver0}_{_yr0}_{_bk0}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")
                        _fallback = _fallback.drop(columns=['_short_id'], errors='ignore')
                        matched_m = _fallback
                if not matched_m.empty:
                    all_items.append(matched_m)
            if not df_v.empty:
                uc = '單元' if '單元' in df_v.columns else None
                dv = df_v.copy()
                if uc is None:
                    dv['單元'] = '拼單字'
                mv = _match_ids(dv, rv_q_ids, extra_prefix="V_")
                if not mv.empty:
                    mv['_type'] = 'vocab'
                    all_items.append(mv)
            if not df_r.empty:
                dr = df_r.copy()
                dr['題目ID'] = _rowmap(dr, lambda r: f"R_{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")
                mr = dr[dr['題目ID'].isin(rv_q_ids)].copy()
                if not mr.empty:
                    mr['_type'] = 'reading'
                    all_items.append(mr)
            if not df_rm.empty:
                drm = df_rm.copy()
                drm['題目ID'] = _rowmap(drm, lambda r: f"RM_{r.get('版本','')}_{r.get('年度','')}_{r.get('冊編號','')}_{r.get('單元','')}_{r.get('課編號','')}_{r.get('句編號','')}")
                mrm = drm[drm['題目ID'].isin(rv_q_ids)].copy()
                if not mrm.empty:
                    mrm['_type'] = 'reading_mcq'
                    all_items.append(mrm)
            # 聽力音標
            if not df_lp.empty:
                dlp_rv = df_lp.copy()
                dlp_rv['題目ID'] = _rowmap(dlp_rv, _get_lp_qid)
                dlp_rv['_type']  = 'listen_phon'
                mlp = dlp_rv[dlp_rv['題目ID'].isin(rv_q_ids)].copy()
                if not mlp.empty:
                    all_items.append(mlp)
            # 聽力句子重組
            if not df_ls.empty:
                dls_rv = df_ls.copy()
                dls_rv['題目ID'] = _rowmap(dls_rv, _get_ls_qid)
                dls_rv['_type']  = 'listen_sent'
                mls = dls_rv[dls_rv['題目ID'].isin(rv_q_ids)].copy()
                if not mls.empty:
                    all_items.append(mls)

            # 若題庫找不到，改用 logs 裡的題目ID直接建立簡易題目列表
            if not all_items and not my_logs.empty:
                matched_logs = my_logs[
                    my_logs['題目ID'].isin(rv_q_ids) &
                    (~my_logs['結果'].str.contains('📖', na=False))
                ].copy()
                if not matched_logs.empty:
                    # 用 logs 裡的唯一題目ID建立簡易題目列表
                    unique_qids = matched_logs.drop_duplicates('題目ID')[['題目ID']].copy()
                    unique_qids['題目'] = unique_qids['題目ID']  # 暫用 ID 作為題目顯示
                    all_items.append(unique_qids)
        elif rv_filter == "⚙️ 依範圍" and rv_v and rv_l:
            # 重組題
            dq = df_q[
                (df_q['版本'] == rv_v) & (df_q['單元'] == rv_u) &
                (df_q['年度'] == rv_y) & (df_q['冊編號'] == rv_b) &
                (df_q['課編號'] == rv_l)
            ].copy()
            if not dq.empty:
                dq['題目ID'] = _rowmap(dq, lambda r: _get_qid(r))
                all_items.append(dq)
            # 單選題
            if not df_mcq.empty:
                dm = df_mcq[
                    (df_mcq['版本'] == rv_v) &
                    (df_mcq['年度'] == rv_y) & (df_mcq['冊編號'] == rv_b) &
                    (df_mcq['課編號'] == rv_l)
                ].copy()
                if not dm.empty:
                    dm['題目ID'] = _rowmap(dm, lambda r: _get_qid(r))
                    all_items.append(dm)
            # 朗讀題
            if not df_r.empty:
                drv = df_r[
                    (df_r['版本'] == rv_v) &
                    (df_r['年度'] == rv_y) & (df_r['冊編號'] == rv_b) &
                    (df_r['課編號'] == rv_l)
                ].copy()
                if not drv.empty:
                    drv['題目ID'] = _rowmap(drv, lambda r: f"R_{_get_qid(r)}")
                    drv['_type'] = 'reading'
                    all_items.append(drv)
            # 拼單字
            if not df_v.empty:
                dvr = df_v[
                    (df_v['版本'] == rv_v) &
                    (df_v['年度'] == rv_y) & (df_v['冊編號'] == rv_b) &
                    (df_v['課編號'] == rv_l)
                ].copy()
                if not dvr.empty:
                    dvr['單元'] = dvr.get('單元', '拼單字')
                    dvr['題目ID'] = _rowmap(dvr, lambda r: f"V_{_get_qid(r)}")
                    dvr['_type'] = 'vocab'
                    all_items.append(dvr)
            # 閱讀單句
            if not df_rm.empty:
                drm = df_rm[
                    (df_rm['版本'] == rv_v) &
                    (df_rm['年度'] == rv_y) & (df_rm['冊編號'] == rv_b) &
                    (df_rm['課編號'] == rv_l)
                ].copy()
                if not drm.empty:
                    drm['題目ID'] = _rowmap(drm, lambda r: f"RM_{_get_qid(r)}")
                    drm['_type'] = 'reading_mcq'
                    all_items.append(drm)
            # 聽力音標（依範圍）
            if not df_lp.empty:
                dlp_range = df_lp.copy()
                dlp_range['題目ID'] = _rowmap(dlp_range, _get_lp_qid)
                dlp_range['_type']  = 'listen_phon'
                # 依版本/年度/冊/課篩選（聽力音標沒有年度/冊/課欄位，只用版本）
                if rv_v:
                    dlp_range = dlp_range[dlp_range['版本'] == rv_v]
                if not dlp_range.empty:
                    all_items.append(dlp_range)

        if not all_items:
            st.error("❌ 找不到題目，請重新選擇")

        else:
            df_rv = pd.concat(all_items, ignore_index=True)

            # 計算統計（在篩選前，用雙向ID比對）
            total_count = len(df_rv)
            if not my_logs.empty and '題目ID' in my_logs.columns:
                all_qids = set(df_rv['題目ID'].tolist())
                # 同時加入任務原始 ID（版本可能不同，如 3688 vs 歷屆聯考）
                if rv_q_ids:
                    all_qids |= set(rv_q_ids)
                # 同時產生有V_和無V_的版本來比對logs
                all_qids_alt = set()
                for qid in all_qids:
                    if qid.startswith('V_'):
                        all_qids_alt.add(qid[2:])
                    else:
                        all_qids_alt.add(f"V_{qid}")
                all_match = all_qids | all_qids_alt

                logs_in_scope = my_logs[
                    my_logs['題目ID'].isin(all_match) &
                    (~my_logs['結果'].str.contains('📖', na=False))
                ].copy()
                answered_ids = set(logs_in_scope['題目ID'].tolist())


                wrong_ever   = set(logs_in_scope[logs_in_scope['結果'] == '❌']['題目ID'].tolist())
                if '時間' in logs_in_scope.columns and not logs_in_scope.empty:
                    last_ans     = logs_in_scope.sort_values('時間').groupby('題目ID').last().reset_index()
                    last_correct = set(last_ans[last_ans['結果'] == '✅']['題目ID'].tolist())
                else:
                    last_correct = set(logs_in_scope[logs_in_scope['結果'] == '✅']['題目ID'].tolist())
            else:
                answered_ids = set()
                wrong_ever   = set()
                last_correct = set()

            # 計算每題複習次數
            review_counts = {}  # qid -> 複習次數
            if not my_logs.empty and '題目ID' in my_logs.columns:
                rv_logs = my_logs[my_logs['結果'] == '📖 複習'].copy()
                for qid_r in df_rv['題目ID'].tolist():
                    qid_r_alt = qid_r[2:] if qid_r.startswith('V_') else f"V_{qid_r}"
                    cnt = len(rv_logs[rv_logs['題目ID'].isin([qid_r, qid_r_alt])])
                    review_counts[qid_r] = cnt

            # 依顯示範圍篩選
            if rv_scope == "✏️ 已經答題":
                df_rv = df_rv[df_rv['題目ID'].isin(answered_ids) |
                              df_rv['題目ID'].apply(lambda x: x[2:] if x.startswith('V_') else f"V_{x}").isin(answered_ids)]
            elif rv_scope == "❌ 只看錯題":
                df_rv = df_rv[df_rv['題目ID'].isin(wrong_ever) |
                              df_rv['題目ID'].apply(lambda x: x[2:] if x.startswith('V_') else f"V_{x}").isin(wrong_ever)]
            elif rv_scope == "❓ 只看未作答":
                df_rv = df_rv[~(df_rv['題目ID'].isin(answered_ids) |
                                df_rv['題目ID'].apply(lambda x: x[2:] if x.startswith('V_') else f"V_{x}").isin(answered_ids))]
            elif rv_scope == "🔄 複習次數少的優先":
                df_rv['_rv_cnt'] = df_rv['題目ID'].apply(lambda x: review_counts.get(x, 0))
                df_rv = df_rv.sort_values('_rv_cnt', ascending=True).drop(columns=['_rv_cnt'])

            st.session_state['rv_items']        = df_rv.to_dict('records')
            st.session_state['rv_my_logs']      = my_logs.reset_index(drop=True) if not my_logs.empty else []  # V2.9.609：存表格，不轉成一大串 dict
            st.session_state['rv_review_counts'] = review_counts
            st.session_state['rv_stats']        = {
                'total':        total_count,
                'answered':     len(answered_ids),
                'wrong_ever':   len(wrong_ever),
                'last_correct': len(last_correct),
            }
            st.rerun()

    # ── 復習列表顯示 ──────────────────────────────────────────────────
    if st.session_state.get('rv_items') is not None:
        rv_items        = st.session_state['rv_items']
        rv_my_logs      = pd.DataFrame(st.session_state.get('rv_my_logs', []))
        rv_stats        = st.session_state.get('rv_stats', {})
        rv_review_counts = st.session_state.get('rv_review_counts', {})

        # 統計卡片
        if rv_stats:
            s1, s2, s3, s4 = st.columns(4)
            s1.metric("📚 總題數",    rv_stats.get('total', 0))
            s2.metric("✏️ 已答題",   rv_stats.get('answered', 0))
            s3.metric("❌ 錯題數",    rv_stats.get('wrong_ever', 0),   help="曾經答錯過（同一題只算一次）")
            s4.metric("✅ 最後答對",  rv_stats.get('last_correct', 0), help="最後一次作答為正確的題數")
            st.divider()

        if not rv_items:
            st.info("✅ 此範圍沒有符合條件的題目。")
        else:
            st.markdown(f"**📋 顯示 {len(rv_items)} 題**")
            st.divider()
            for i, item in enumerate(rv_items, 1):
                qid    = item.get('題目ID', '')
                q_type = item.get('_type', '')
                q_unit = str(item.get('單元', ''))

                if q_type == 'reading' or '朗讀' in q_unit:
                    q_text     = str(item.get('朗讀句子') or item.get('英文句子') or '').strip()
                    q_ans      = q_text
                    type_label = "🎤 朗讀"
                elif q_type == 'vocab' or '單字' in q_unit:
                    q_text     = str(item.get('中文意思') or '').strip()
                    q_ans      = str(item.get('英文單字') or '').strip()
                    type_label = "🔤 單字"
                elif q_type == 'listen_sent':
                    q_text     = str(item.get('聽力重組英文答案') or '').strip()
                    q_ans      = q_text
                    type_label = "🎧 聽力重組"
                elif q_type == 'listen_phon':
                    q_text     = str(item.get('KK符號') or '').strip()
                    q_ans      = q_text
                    type_label = "🎧 聽力音標"
                elif (q_type == 'mcq' or '單選' in q_unit or
                      str(item.get('單選答案') or '').strip() or
                      any(str(item.get(f'選項{o}') or '').strip() for o in ['A','B','C','D'])):
                    q_text     = str(item.get('單選題目') or item.get('中文題目') or '').strip()
                    q_ans      = str(item.get('單選答案') or '').strip()
                    type_label = "🔵 單選"
                else:
                    q_text     = str(item.get('重組中文題目') or item.get('中文題目') or '').strip()
                    q_ans      = str(item.get('重組英文答案') or item.get('英文答案') or '').strip()
                    type_label = "📝 重組"

                q_analysis = str(item.get('解析') or '').strip()

                # 判斷是否已作答（支援新舊ID格式）
                qid_alt = qid[2:] if qid.startswith('V_') else f"V_{qid}"
                if not rv_my_logs.empty and '題目ID' in rv_my_logs.columns:
                    mql = rv_my_logs[
                        (rv_my_logs['題目ID'].isin([qid, qid_alt])) &
                        (~rv_my_logs['結果'].str.contains('📖', na=False))
                    ]
                    if '時間' in mql.columns:
                        mql = mql.sort_values('時間', ascending=True)
                    history    = "".join(mql['結果'].tolist()) if not mql.empty else "未作答"
                    has_answer = not mql.empty
                else:
                    history    = "未作答"
                    has_answer = False

                # 已作答才顯示答案和解析
                if q_type == 'reading' or '朗讀' in q_unit:
                    # 朗讀：永遠顯示答案（英文句子）和 TTS
                    ans_html      = f"<div style='color:#1565c0; font-size:1.1rem; font-weight:600; margin-top:6px;'>🔊 {q_ans}</div>"
                    analysis_html = f"<div style='color:#555; font-size:0.9rem; margin-top:4px;'>📝 {q_analysis}</div>" if q_analysis else ""
                elif q_type == 'listen_phon':
                    # 聽力音標：永遠顯示 KK 符號答案
                    ans_html      = f"<div style='color:#1565c0; font-size:1.2rem; font-weight:600; margin-top:6px;'>🎧 正確音標：{q_ans}</div>"
                    analysis_html = f"<div style='color:#555; font-size:0.9rem; margin-top:4px;'>📝 {q_analysis}</div>" if q_analysis else ""
                elif q_type == 'listen_sent':
                    # 聽力重組：永遠顯示答案和翻譯
                    ls_rv_trans = str(item.get('聽力重組中文翻譯') or '').strip()
                    ans_html      = f"<div style='color:#1565c0; font-size:1.1rem; font-weight:600; margin-top:6px;'>🎧 {q_ans}</div>" + (f"<div style='color:#555; font-size:0.9rem;'>📖 {ls_rv_trans}</div>" if ls_rv_trans else "")
                    analysis_html = ""
                else:
                    ans_html      = f"<div style='color:#2e7d32; font-size:1rem; margin-top:6px;'>✅ 答案：{q_ans}</div>" if has_answer else "<div style='color:#999; font-size:0.9rem; margin-top:6px;'>🔒 作答後才顯示答案</div>"
                    analysis_html = f"<div style='color:#555; font-size:0.9rem; margin-top:4px;'>📝 {q_analysis}</div>" if (q_analysis and has_answer) else ""
                history_html  = f"<div style='font-size:0.9rem; margin-top:6px;'>📊 我的記錄：{history}</div>"

                # 複習次數（只有已作答才顯示）
                rv_cnt      = rv_review_counts.get(qid, 0)
                rv_cnt_html = f"<div style='font-size:0.85rem; color:#888; margin-top:4px;'>🔄 已複習：{rv_cnt} 次</div>" if has_answer else ""

                st.markdown(
                    f"<div style='background:var(--color-background-secondary); border-radius:8px; padding:14px 16px; margin-bottom:4px;'>"
                    f"<div style='font-size:0.8rem; color:gray;'>{type_label}　{i} / {len(rv_items)}</div>"
                    f"<div style='font-size:1.1rem; font-weight:600; white-space:pre-wrap; margin:6px 0;'>{q_text}</div>"
                    f"{ans_html}"
                    f"{analysis_html}"
                    f"{history_html}"
                    f"{rv_cnt_html}"
                    f"</div>",
                    unsafe_allow_html=True
                )

                # 朗讀題：三種 TTS 模型音檔（session_state 快取）
                if q_type == 'reading' or '朗讀' in q_unit:
                    st.markdown("**🔊 朗讀音檔（點選產生並播放）**")
                    _tts_options = [
                        ("🎙️ 高清女聲",   "tts-1-hd", "nova",  0.6,  f"rv_tts_{i}_{qid}_hd_nova",   False),
                        ("🎙️ 高清男聲",   "tts-1-hd", "onyx",  0.6,  f"rv_tts_{i}_{qid}_hd_onyx",   False),
                        ("🎙️ 標準自然聲", "tts-1",    "alloy", 0.6,  f"rv_tts_{i}_{qid}_std_alloy",  True),
                    ]
                    for _label, _model, _voice, _speed, _tts_key, _auto in _tts_options:
                        _data_key = f"data_{_tts_key}"
                        # 標準自然聲：自動產生，直接顯示播放器
                        if _auto:
                            if not st.session_state.get(_data_key) and q_ans:
                                with st.spinner(f"{_label} 產生中..."):
                                    try:
                                        import openai as _oai_rv, base64 as _b64rv
                                        _cl = _oai_rv.OpenAI(api_key=st.secrets.get("OPENAI_API_KEY",""))
                                        _raw = _cl.audio.speech.create(
                                            model=_model, voice=_voice, input=q_ans, speed=_speed
                                        ).content
                                        st.session_state[_data_key] = _b64rv.b64encode(_raw).decode()
                                        _cap_ss_audio(_data_key)
                                    except Exception as _e:
                                        st.caption(f"🔇 {_label} 失敗：{_e}")
                            if st.session_state.get(_data_key):
                                import base64 as _b64rv2
                                st.caption(f"{_label}（{_model}，{_speed}x）")
                                st.audio(_b64rv2.b64decode(st.session_state[_data_key]), format="audio/mp3")
                        else:
                            # 其他兩種：按鈕觸發
                            _col1, _col2 = st.columns([1, 3])
                            if _col1.button(_label, key=f"btn_{_tts_key}", use_container_width=True):
                                if not st.session_state.get(_data_key) and q_ans:
                                    with st.spinner("產生中..."):
                                        try:
                                            import openai as _oai_rv, base64 as _b64rv
                                            _cl = _oai_rv.OpenAI(api_key=st.secrets.get("OPENAI_API_KEY",""))
                                            _raw = _cl.audio.speech.create(
                                                model=_model, voice=_voice, input=q_ans, speed=_speed
                                            ).content
                                            st.session_state[_data_key] = _b64rv.b64encode(_raw).decode()
                                            _cap_ss_audio(_data_key)
                                        except Exception as _e:
                                            _col2.caption(f"🔇 失敗：{_e}")
                            if st.session_state.get(_data_key):
                                import base64 as _b64rv2
                                _col2.audio(_b64rv2.b64decode(st.session_state[_data_key]), format="audio/mp3")
                            else:
                                _col2.caption("← 點左側按鈕產生音檔")
                    st.caption("🤖 音檔由 OpenAI TTS 產生（tts-1 / tts-1-hd 模型，速度 0.6x）")

                # 聽力音標：播放原始音檔
                if q_type == 'listen_phon':
                    lp_rv_num = str(item.get('總編號', '')).strip()
                    lp_rv_sym = str(item.get('KK符號', '')).strip()
                    try:
                        _lp_rv_key = f"{int(lp_rv_num):02d}-{lp_rv_sym}".lower()
                    except:
                        _lp_rv_key = f"{lp_rv_num}-{lp_rv_sym}".lower()
                    _rv_audio_index = load_audio_file_index()
                    _rv_file_id = _rv_audio_index.get(_lp_rv_key, "")
                    if _rv_file_id:
                        _rv_audio_data_key = f"rv_lp_audio_{i}_{qid}"
                        if not st.session_state.get(_rv_audio_data_key):
                            try:
                                import requests as _req_rv_lp
                                _rv_r = _req_rv_lp.get(get_audio_url(_rv_file_id), timeout=8)
                                if _rv_r.status_code == 200:
                                    import base64 as _b64_rv_lp
                                    st.session_state[_rv_audio_data_key] = _b64_rv_lp.b64encode(_rv_r.content).decode()
                                    _cap_ss_audio(_rv_audio_data_key)
                            except:
                                pass
                        if st.session_state.get(_rv_audio_data_key):
                            import base64 as _b64_rv_lp2
                            st.markdown("**🎧 聆聽音檔：**")
                            st.audio(_b64_rv_lp2.b64decode(st.session_state[_rv_audio_data_key]), format="audio/mp3")
                    else:
                        st.caption(f"⚠️ 找不到音檔：{_lp_rv_key}")

                # 聽力句子重組：TTS 音檔
                if q_type == 'listen_sent':
                    ls_rv_ans   = str(item.get('聽力重組英文答案') or '').strip()
                    ls_rv_trans = str(item.get('聽力重組中文翻譯') or '').strip()
                    ls_rv_tts_key = f"rv_ls_tts_{i}_{qid}"
                    if not st.session_state.get(ls_rv_tts_key) and ls_rv_ans:
                        with st.spinner("🔊 產生音檔..."):
                            try:
                                import openai as _oai_rv_ls, base64 as _b64_rv_ls
                                _cl_rv_ls = _oai_rv_ls.OpenAI(api_key=st.secrets.get("OPENAI_API_KEY",""))
                                _raw_rv_ls = _cl_rv_ls.audio.speech.create(
                                    model="tts-1", voice="alloy", input=ls_rv_ans, speed=0.8
                                ).content
                                st.session_state[ls_rv_tts_key] = _b64_rv_ls.b64encode(_raw_rv_ls).decode()
                            except Exception as _e_rv_ls:
                                st.caption(f"🔇 失敗：{_e_rv_ls}")
                    if st.session_state.get(ls_rv_tts_key):
                        import base64 as _b64_rv_ls2
                        st.markdown("**🎧 聆聽音檔：**")
                        st.audio(_b64_rv_ls2.b64decode(st.session_state[ls_rv_tts_key]), format="audio/mp3")
                    if ls_rv_trans:
                        st.info(f"📖 中文翻譯：{ls_rv_trans}")

                # 複習按鈕（只有已作答才顯示）
                if has_answer:
                    if st.button("🔄 我已複習這題", key=f"rv_done_{i}_{qid}", use_container_width=True):
                        log_data = pd.DataFrame([{
                            "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                            "姓名":    user_name,
                            "分組":    st.session_state.group_id,
                            "題目ID":  qid,
                            "結果":    "📖 複習",
                            "學生答案": "",
                            "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                        }])
                        if append_to_sheet("logs", log_data):
                            rv_review_counts[qid] = rv_review_counts.get(qid, 0) + 1
                            st.session_state['rv_review_counts'] = rv_review_counts
                            st.success(f"✅ 已記錄複習！這題已複習 {rv_review_counts[qid]} 次")
                st.markdown("<div style='margin-bottom:10px;'></div>", unsafe_allow_html=True)

    show_version_caption()

# ------------------------------------------------------------------------------
# 📦 【盒子 D：練習引擎】
# ------------------------------------------------------------------------------
if st.session_state.quiz_loaded:
    # 追蹤實際作答題數（跳過的題不算）
    if 'answered_count' not in st.session_state:
        st.session_state['answered_count'] = 0

    # V2.9.624：單字、文法（單選）題目順序打亂（要在接續作答之前，接續才找得到位置）
    try:
        _qord_shuffle()
    except Exception:
        pass
    # V2.9.550：快速作答-接續上一次作答 → 跳到上次最後作答的下一題
    if "_resume_after_qid" in st.session_state:
        _rq = str(st.session_state.pop("_resume_after_qid") or "")
        _n_ql = len(st.session_state.quiz_list)
        if _rq and _rq != "-":
            _alts = {_rq, _rq[2:] if _rq.startswith("V_") else f"V_{_rq}"}
            _pos = next((i for i, _qq in enumerate(st.session_state.quiz_list) if str(_qq.get("題目ID", "")) in _alts), None)
            if _pos is not None and _pos + 1 < _n_ql:
                st.session_state.q_idx = _pos + 1
                st.toast(f"⏩ 接續上一次作答：從第 {_pos + 2} 題開始")
            elif _pos is not None:
                st.session_state.q_idx = 0
                st.toast("上次已做到最後一題，從第 1 題重新開始")
            else:
                st.toast("找不到上次作答的題目，從第 1 題開始")
        else:
            st.toast("這個任務還沒有作答紀錄，從第 1 題開始")
    total_q    = len(st.session_state.quiz_list)
    answered_c = st.session_state.get('answered_count', 0)
    _practice_mode = st.session_state.get('practice_mode', False)
    _race_mode     = st.session_state.get('race_mode', False)
    _quick_mode    = st.session_state.get('quick_mode', False)
    _shadow_mode   = st.session_state.get('shadow_mode', False)
    _typing_mode   = st.session_state.get('typing_mode', False)
    _typing_target = int(st.session_state.get('typing_target', 3))
    _replay_mode   = st.session_state.get('replay_mode', False)
    _replay_per_q  = int(st.session_state.get('replay_per_q', 5))
    _replay_loops  = int(st.session_state.get('replay_loops', 2))
    _ec_mode       = st.session_state.get('ec_mode', False)
    _mode_label    = "🏆 競賽模式" if _race_mode else ("🏋️ 練習模式" if _practice_mode else ("⚡ 快速答題" if _quick_mode else ("🎤 跟著唸和錄音" if _shadow_mode else ("⌨️ 多次打字練習" if _typing_mode else ("🔊 多次撥放" if _replay_mode else ("🇨🇳 英選中" if _ec_mode else ""))))))

    # ── 單題計時 ──────────────────────────────────────────────────────────
    import time as _time_sys
    _q_timer_key = f"_q_start_time_{st.session_state.q_idx}"
    # 若剛開始新任務（answered_count=0），清除所有舊計時器確保從90秒開始
    if st.session_state.get('answered_count', 0) == 0 and not st.session_state.get('_timers_cleared'):
        for _kt in list(st.session_state.keys()):
            if _kt.startswith("_q_start_time_"):
                st.session_state.pop(_kt, None)
        st.session_state['_timers_cleared'] = True
    if not st.session_state.get(_q_timer_key):
        st.session_state[_q_timer_key] = _time_sys.time()
    _q_elapsed  = int(_time_sys.time() - st.session_state[_q_timer_key])
    _idle_limit = 90
    # V2.9.627：答完看解析的時間不算在限時裡（閱讀題組整篇共用的計時也暫停），
    #            按下一題後倒數從原本剩下的時間繼續，不會一進下一題就「時間到」
    try:
        _qp_at = st.session_state.get("_qt_pause_at")
        if st.session_state.get("show_analysis"):
            if not _qp_at:
                st.session_state["_qt_pause_at"] = _time_sys.time()
        elif _qp_at:
            _qp_gap = max(0.0, _time_sys.time() - float(_qp_at))
            _qp_dl = st.session_state.get("_qt_deadlines") or {}
            for _qp_k in list(_qp_dl.keys()):
                _qp_dl[_qp_k] = _qp_dl[_qp_k] + _qp_gap
            st.session_state.pop("_qt_pause_at", None)
    except Exception:
        st.session_state.pop("_qt_pause_at", None)
    # V2.9.544：閱讀題組的小題不單題計時（只算整個題組的時間）
    try:
        _cur_q0 = st.session_state.quiz_list[st.session_state.q_idx]
        _no_q_timer = bool(str(_cur_q0.get("題組") or "").strip()) or _cur_q0.get("_type") == "reading_mcq"
        # V2.9.599：單字重組題由題內 120 秒倒數計時（老師設 0 = 不限時則改為閒置 120 秒）
        if _cur_q0.get("_type") == "vocab":
            if int(_cur_q0.get("_vocab_timer", 0) or 0) > 0:
                _no_q_timer = True
            else:
                _idle_limit = VT_Q_LIMIT
    except Exception:
        _no_q_timer = False

    # 90 秒閒置：寫入超時記錄並跳回任務列表（多次打字練習模式跳過）
    _rd_recorded = bool(st.session_state.get("rd_batch_mode")) and st.session_state.q_idx in (st.session_state.get("rd_batch") or {})
    if _q_elapsed >= _idle_limit and not st.session_state.get("show_analysis") and not _typing_mode and not _replay_mode and not _ec_mode and not _no_q_timer and not _rd_recorded:
        import pandas as _pd_timeout
        _timeout_row = {
            "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"),
            "姓名": st.session_state.user_name,
            "分組": st.session_state.group_id,
            "題目ID": st.session_state.quiz_list[st.session_state.q_idx].get("題目ID", "N/A") if st.session_state.quiz_list else "N/A",
            "結果": "⏰ 超時",
            "學生答案": "",
            "分數": "",
            "任務名稱": st.session_state.get("current_task_name", ""),
            "作答秒數": _q_elapsed,
        }
        append_to_sheet("logs", _pd_timeout.DataFrame([_timeout_row]))
        _ar_key = f"timer_refresh_{st.session_state.q_idx}"
        st.session_state.pop(_ar_key, None)
        st.session_state.update({
            "quiz_loaded": False, "range_confirmed": False,
            "show_analysis": False, "current_res": "",
        })
        st.warning(f"⏰ 閒置超過 {_idle_limit} 秒，自動返回任務列表。")
        st.rerun()
    # 快速答題：答完自動跳下一題
    if _quick_mode and st.session_state.get('show_analysis') and st.session_state.get('_quick_auto_next'):
        st.session_state.pop('_quick_auto_next', None)
        _clear_q()
        if st.session_state.q_idx + 1 < len(st.session_state.quiz_list):
            st.session_state.q_idx += 1
        else:
            st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "quick_mode": False})
        st.rerun()
    # 競賽/練習模式進入第一題：強制清除對錯狀態
    if (_race_mode or _practice_mode or _quick_mode) and st.session_state.get('q_idx', 0) == 0:
        if not st.session_state.get('_first_q_cleared'):
            st.session_state['show_analysis'] = False
            st.session_state['current_res']   = ""
            st.session_state['_first_q_cleared'] = True
    elif st.session_state.get('q_idx', 0) > 0:
        st.session_state.pop('_first_q_cleared', None)
    # 計時顯示（多次打字練習模式不顯示倒數）
    _answered_now = st.session_state.get('answered_count', 0)
    if _typing_mode or _replay_mode or _ec_mode or _no_q_timer:
        if not st.session_state.get("show_analysis"):
            st.markdown(f"### 🔴 練習中 (第 {st.session_state.q_idx + 1} / {total_q} 題　｜　已作答 {_answered_now} 題) {_mode_label}")
        else:
            st.markdown(f"### 🔴 練習中 (第 {st.session_state.q_idx + 1} / {total_q} 題　｜　已作答 {_answered_now} 題) {_mode_label}")
    else:
        _remain = max(0, _idle_limit - _q_elapsed)
        _timer_color = "🔴" if _remain <= 15 else ("🟡" if _remain <= 30 else "🟢")
        if not st.session_state.get("show_analysis"):
            st.markdown(f"### 🔴 練習中 (第 {st.session_state.q_idx + 1} / {total_q} 題　｜　已作答 {_answered_now} 題　｜　{_timer_color} {_remain}秒) {_mode_label}")
        else:
            st.markdown(f"### 🔴 練習中 (第 {st.session_state.q_idx + 1} / {total_q} 題　｜　已作答 {_answered_now} 題) {_mode_label}")
    q = st.session_state.quiz_list[st.session_state.q_idx]

    # ── 跟著唸模式 ────────────────────────────────────────────────────────
    if _shadow_mode:
        _sh_ans = str(q.get('重組英文答案') or q.get('英文答案') or q.get('英文單字') or '').strip()
        _sh_zh  = str(q.get('重組中文題目') or q.get('中文意思') or q.get('中文') or '').strip()
        # 用 q_idx + 內容 hash 作為唯一 key，確保換題一定重新載入
        import hashlib as _hl
        _sh_hash = _hl.md5(_sh_ans.encode()).hexdigest()[:8]
        _sh_f_key = f"shadow_tts_f_{st.session_state.q_idx}_{_sh_hash}"
        _sh_m_key = f"shadow_tts_m_{st.session_state.q_idx}_{_sh_hash}"

        # 顯示英文和中文
        st.markdown(f"## 🔊 {_sh_ans}")
        if _sh_zh:
            st.markdown(f"**📖 {_sh_zh}**")
        st.divider()

        # 載入 TTS
        if _sh_ans and (not st.session_state.get(_sh_f_key) or not st.session_state.get(_sh_m_key)):
            with st.spinner("載入語音..."):
                try:
                    import openai as _oai_sh, base64 as _b64_sh
                    _cli_sh = _oai_sh.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                    if not st.session_state.get(_sh_f_key):
                        _tf = _cli_sh.audio.speech.create(model="tts-1", voice="nova", input=_sh_ans).content
                        st.session_state[_sh_f_key] = _b64_sh.b64encode(_tf).decode()
                    if not st.session_state.get(_sh_m_key):
                        _tm = _cli_sh.audio.speech.create(model="tts-1", voice="onyx", input=_sh_ans).content
                        st.session_state[_sh_m_key] = _b64_sh.b64encode(_tm).decode()
                    st.rerun()
                except Exception as _e_sh:
                    st.error(f"TTS 載入失敗：{_e_sh}")

        # 顯示播放器
        if st.session_state.get(_sh_f_key) or st.session_state.get(_sh_m_key):
            import base64 as _b64_sh, io as _io_sh
            _sc1, _sc2 = st.columns(2)
            if st.session_state.get(_sh_m_key):
                _sc1.caption("🎵 男聲（自動播放×2，0.75倍速）")
                _m_b64 = st.session_state[_sh_m_key]
                import streamlit.components.v1 as _cv1_sh
                _sc1.empty()
                _cv1_sh.html(f"""
                <audio id="male_audio" src="data:audio/mpeg;base64,{_m_b64}" style="width:100%;display:block" controls></audio>
                <script>
                var a = document.getElementById('male_audio');
                var count = 0;
                a.playbackRate = 0.75;
                a.play();
                a.onended = function(){{
                    count++;
                    if(count < 2){{ a.currentTime=0; a.play(); }}
                }};
                </script>
                """, height=60)
            if st.session_state.get(_sh_f_key):
                _sc2.caption("🎵 自然聲音")
                _sc2.audio(_io_sh.BytesIO(_b64_sh.b64decode(st.session_state[_sh_f_key])), format="audio/mpeg")

        # 學生錄音（選填）
        st.markdown("**🎙️ 自我練習錄音（選填）**")
        _sh_rec = st.audio_input("點擊錄音", key=f"shadow_rec_{st.session_state.q_idx}_{_sh_hash}", label_visibility="collapsed")
        if _sh_rec:
            _sh_score_key = f"shadow_score_{st.session_state.q_idx}_{_sh_hash}"
            if st.button("🤖 AI 評分", key=f"sh_ai_{st.session_state.q_idx}", type="primary"):
                with st.spinner("🔄 評分中，請稍候..."):
                    try:
                        import openai as _oai_sc, re as _re_sc
                        _cli_sc = _oai_sc.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                        # Whisper STT
                        _sh_rec.seek(0)
                        _transcript = _cli_sc.audio.transcriptions.create(
                            model="whisper-1",
                            file=("audio.wav", _sh_rec, "audio/wav"),
                            language="en"
                        )
                        _stt = _transcript.text.strip()
                        _std_clean = _re_sc.sub(r'[.,?!:;\'\"()\-]', '', _sh_ans).strip()
                        _stt_clean  = _re_sc.sub(r'[.,?!:;\'\"()\-]', '', _stt).strip()
                        # GPT-4o-mini 評分
                        _score_resp = _cli_sc.chat.completions.create(
                            model="gpt-4o-mini", max_tokens=10,
                            messages=[{"role": "user", "content":
                                f"You are an English pronunciation evaluator.\n"
                                f"Standard: \"{_std_clean}\"\nStudent said: \"{_stt_clean}\"\n"
                                f"Score accuracy 0-100. Reply with ONLY a single integer."}]
                        )
                        _score = max(0, min(100, int(_re_sc.sub(r'[^0-9]', '', _score_resp.choices[0].message.content.strip()) or '0')))
                        _emoji = "✅ 優秀！" if _score >= 90 else ("🟡 不錯！" if _score >= 70 else ("🟠 需加強" if _score >= 50 else "❌ 請再試試"))
                        st.session_state[_sh_score_key] = {"score": _score, "emoji": _emoji, "stt": _stt}
                        # 寫入 log（參考朗讀格式）
                        import time as _sh_st
                        append_to_sheet("logs", pd.DataFrame([{
                            "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                            "姓名":    st.session_state.user_name,
                            "分組":    st.session_state.group_id,
                            "題目ID":  q.get("題目ID", "N/A"),
                            "結果":    "🎤 跟著唸",
                            "學生答案": _stt,
                            "分數":    _score,
                            "任務名稱": st.session_state.get("current_task_name", ""),
                            "作答秒數": round(_sh_st.time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", _sh_st.time())),
                        }]))
                        st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                        # logs快取由ttl=60自動過期
                        st.rerun()
                    except Exception as _e_sc:
                        st.error(f"評分失敗：{_e_sc}")
            # 顯示評分結果
            if st.session_state.get(_sh_score_key):
                _sr = st.session_state[_sh_score_key]
                st.markdown(f"### {_sr['emoji']} {_sr['score']} 分")
                st.caption(f"AI 聽到：{_sr['stt']}")

        # 四個導航按鈕（移除再聽一次，改為三個）
        st.divider()
        _sh_c1, _sh_c2, _sh_c3 = st.columns(3)
        _total_sh = len(st.session_state.quiz_list)
        _idx_sh   = st.session_state.q_idx

        # 上一題
        if _sh_c1.button("⬅️ 上一題", key="sh_prev", use_container_width=True,
                          disabled=(_idx_sh == 0)):
            st.session_state.update({"ans": [], "shuf": [], "show_analysis": False, "current_res": ""})
            st.session_state.pop(f"_q_start_time_{_idx_sh}", None)
            # 清除所有 shadow TTS（確保換題重新載入）
            for _k in list(st.session_state.keys()):
                if _k.startswith("shadow_tts_"):
                    st.session_state.pop(_k, None)
            st.session_state.q_idx -= 1
            st.rerun()

        # 下一題
        if _sh_c2.button("➡️ 下一題", key="sh_next", use_container_width=True,
                          disabled=(_idx_sh + 1 >= _total_sh), type="primary"):
            import time as _sh_t
            _sh_elapsed = round(_sh_t.time() - st.session_state.get(f"_q_start_time_{_idx_sh}", _sh_t.time()))
            append_to_sheet("logs", pd.DataFrame([{
                "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"),
                "姓名": st.session_state.user_name, "分組": st.session_state.group_id,
                "題目ID": q.get("題目ID", "N/A"), "結果": "🎤 跟著唸",
                "學生答案": "", "分數": "",
                "任務名稱": st.session_state.get("current_task_name", ""),
                "作答秒數": _sh_elapsed,
            }]))
            st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
            st.session_state.update({"ans": [], "shuf": [], "show_analysis": False, "current_res": ""})
            st.session_state.pop(f"_q_start_time_{_idx_sh}", None)
            # 清除所有 shadow TTS（確保換題重新載入）
            for _k in list(st.session_state.keys()):
                if _k.startswith("shadow_tts_"):
                    st.session_state.pop(_k, None)
            st.session_state.q_idx += 1
            st.rerun()

        # 結束
        if _sh_c3.button("🏁 結束", key="sh_end", use_container_width=True):
            st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "shadow_mode": False})
            st.rerun()

        show_version_caption()
        st.stop()
    # ── 跟著唸模式結束 ───────────────────────────────────────────────────
    # 判斷題型：優先用 _type，其次看欄位，最後看單元名稱
    _qtype         = q.get("_type", "")
    _has_mcq_ans   = bool(str(q.get("單選答案") or "").strip())
    _has_mcq_field = any(str(q.get(f"選項{o}") or "").strip() for o in ["A","B","C","D"])
    is_mcq         = _qtype == "mcq" or _has_mcq_ans or _has_mcq_field or "單選" in q.get("單元", "")
    is_reading     = _qtype == "reading" or "朗讀" in q.get("單元", "")
    is_vocab       = _qtype == "vocab"
    is_reading_mcq = _qtype == "reading_mcq"
    is_listen_phon = _qtype == "listen_phon"
    is_listen_sent = _qtype == "listen_sent"
    # 避免 is_mcq 和其他類型衝突
    if is_reading or is_vocab or is_reading_mcq or is_listen_phon or is_listen_sent:
        is_mcq = False

    # 題目標題
    if is_listen_sent:
        # ── 聽力句子重組題 ────────────────────────────────────────────────────
        ls_qid     = q.get("題目ID", "")
        ls_answer  = str(q.get("聽力重組英文答案") or "").strip()
        ls_trans   = str(q.get("聽力重組中文翻譯") or "").strip()
        ls_words   = q.get("_ls_words", _ls_split_words(ls_answer))

        # TTS 音檔（自動產生，natural voice）
        ls_tts_key = f"ls_tts_{st.session_state.q_idx}_{ls_qid}"
        if not st.session_state.get(ls_tts_key) and ls_answer:
            with st.spinner("🔊 產生聆聽音檔..."):
                try:
                    import openai as _oai_ls, base64 as _b64_ls
                    _cl_ls = _oai_ls.OpenAI(api_key=st.secrets.get("OPENAI_API_KEY",""))
                    _raw_ls = _cl_ls.audio.speech.create(
                        model="tts-1", voice="alloy", input=ls_answer, speed=0.8
                    ).content
                    st.session_state[ls_tts_key] = _b64_ls.b64encode(_raw_ls).decode()
                except Exception as _e_ls:
                    st.caption(f"🔇 音檔產生失敗：{_e_ls}")
        st.markdown("**🎧 請聆聽音檔，重組成正確句子：**")
        if st.session_state.get(ls_tts_key):
            import base64 as _b64_ls2
            st.audio(_b64_ls2.b64decode(st.session_state[ls_tts_key]), format="audio/mp3")

        already_ls = st.session_state.get("show_analysis", False)

        # 答案顯示區
        ls_ans_key  = f"ls_ans_{st.session_state.q_idx}"
        ls_used_key = f"ls_used_{st.session_state.q_idx}"
        ls_shuf_key = f"ls_shuf_{st.session_state.q_idx}"
        if ls_shuf_key not in st.session_state:
            import random as _rls
            _rls_words = ls_words.copy()
            _rls.shuffle(_rls_words)
            st.session_state[ls_shuf_key] = _rls_words
        if ls_ans_key not in st.session_state:
            st.session_state[ls_ans_key] = []
        if ls_used_key not in st.session_state:
            st.session_state[ls_used_key] = []

        current_ls_ans = st.session_state[ls_ans_key]
        shuffled_words = st.session_state[ls_shuf_key]
        used_ls        = set(st.session_state[ls_used_key])

        # 顯示已選單字
        if current_ls_ans:
            ans_html_ls = " ".join([
                f"<span style='display:inline-block;padding:4px 10px;margin:2px;background:#4a90d9;color:white;border-radius:6px;font-size:1.1rem;font-weight:600;'>{w}</span>"
                for w in current_ls_ans
            ])
        else:
            ans_html_ls = "<span style='color:#aaa;font-size:1rem;'>點選下方單字</span>"
        st.markdown(f"<div style='padding:10px;min-height:45px;background:#f0f4ff;border-radius:8px;margin-bottom:6px;'>{ans_html_ls}</div>", unsafe_allow_html=True)

        # 退回/清除按鈕
        if not already_ls:
            _lsc1, _lsc2 = st.columns(2)
            if _lsc1.button("⬅️ 退回一步", key=f"ls_back_{st.session_state.q_idx}", use_container_width=True):
                if current_ls_ans:
                    st.session_state[ls_ans_key].pop()
                    used = st.session_state[ls_used_key]
                    if used:
                        used.pop()
                    st.session_state[ls_used_key] = used
                    st.rerun()
            if _lsc2.button("🗑️ 全部清除", key=f"ls_clear_{st.session_state.q_idx}", use_container_width=True):
                st.session_state[ls_ans_key] = []
                st.session_state[ls_used_key] = []
                st.rerun()

            # 單字按鈕（固定8欄）
            NUM_COLS_LS = min(len(shuffled_words), 4 if st.session_state.get('mcq_cols', 2) == 1 else 8)
            if NUM_COLS_LS > 0:
                cols_ls = st.columns(NUM_COLS_LS)
                for wi, word in enumerate(shuffled_words):
                    col = cols_ls[wi % NUM_COLS_LS]
                    if wi in used_ls:
                        col.button("·", key=f"ls_w_{st.session_state.q_idx}_{wi}", use_container_width=True, disabled=True)
                    else:
                        if col.button(word, key=f"ls_w_{st.session_state.q_idx}_{wi}", use_container_width=True):
                            st.session_state[ls_ans_key].append(word)
                            st.session_state[ls_used_key].append(wi)
                            st.rerun()

            # 全部選完自動檢查
            if len(current_ls_ans) == len(shuffled_words) and not already_ls:
                _ls_user = " ".join(current_ls_ans)
                _ls_correct_clean = " ".join(_ls_split_words(ls_answer))
                _ls_ok = _ls_user.lower() == _ls_correct_clean.lower()
                try:
                    import time as _tls
                    sb_ls  = get_supabase()
                    en_ls  = _to_en_logs({
                        "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                        "姓名":    st.session_state.user_name,
                        "分組":    st.session_state.group_id,
                        "題目ID":  ls_qid,
                        "結果":    "✅" if _ls_ok else "❌",
                        "學生答案": _ls_user,
                        "分數":    "",
                        "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                    })
                    _insert_log(sb_ls, en_ls)
                    _tls.sleep(0.3)
                    st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                    # logs快取由ttl=60自動過期
                except Exception as _e_ls2:
                    st.error(f"寫入失敗：{_e_ls2}")
                st.session_state.update({
                    "current_res":   "✅ 正確！" if _ls_ok else f"❌ 錯誤！",
                    "show_analysis": True
                })
                st.rerun()

            # 手動送出按鈕
            if st.button("✅ 檢查作答結果", type="primary", use_container_width=True, key=f"ls_submit_{st.session_state.q_idx}"):
                _ls_user2 = " ".join(current_ls_ans)
                _ls_ok2   = _ls_user2.lower() == " ".join(_ls_split_words(ls_answer)).lower()
                try:
                    import time as _tls2
                    sb_ls2 = get_supabase()
                    en_ls2 = _to_en_logs({
                        "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                        "姓名":    st.session_state.user_name,
                        "分組":    st.session_state.group_id,
                        "題目ID":  ls_qid,
                        "結果":    "✅" if _ls_ok2 else "❌",
                        "學生答案": _ls_user2,
                        "分數":    "",
                        "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                    })
                    _insert_log(sb_ls2, en_ls2)
                    _tls2.sleep(0.3)
                    st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                    # logs快取由ttl=60自動過期
                except:
                    pass
                st.session_state.update({
                    "current_res":   "✅ 正確！" if _ls_ok2 else "❌ 錯誤！",
                    "show_analysis": True
                })
                st.rerun()

        # 結果顯示
        if already_ls:
            res_ls = st.session_state.get("current_res", "")
            if "✅" in res_ls:
                st.success(res_ls)
            else:
                st.error(res_ls)
            st.markdown(f"**正確答案：** {ls_answer}")
            if ls_trans:
                st.info(f"📖 中文翻譯：{ls_trans}")

    elif is_listen_phon:
        # ── 聽力音標題 ──────────────────────────────────────────────────────
        lp_qid     = q.get("題目ID", "")
        lp_num     = str(q.get("總編號", "")).strip()
        lp_correct = str(q.get("KK符號", "")).strip().strip("[]").strip()
        lp_opts    = q.get("_lp_opts", [])  # [{"KK符號":..., "總編號":...}, ...]
        lp_correct_opt = q.get("_lp_correct_opt", "A")

        # 音檔 key：總編號補零2位 + "-" + KK符號，例如 "01-p"
        audio_index = load_audio_file_index()
        try:
            file_key = f"{int(lp_num):02d}-{lp_correct}".lower()
        except:
            file_key = f"{lp_num}-{lp_correct}".lower()
        file_id     = audio_index.get(file_key, "")
        # 若找不到，也嘗試純數字補零
        if not file_id:
            try:
                alt_key = f"{int(lp_num):02d}".lower()
                file_id = audio_index.get(alt_key, "")
            except:
                pass
        if file_id:
            st.markdown("**🎧 請聆聽音檔，選出正確的 KK 音標：**")
            # 優先用預載快取（下一題按鈕預先載入）
            _lp_cache_key = f"lp_audio_{st.session_state.q_idx}_{lp_qid}"
            if not st.session_state.get(_lp_cache_key):
                try:
                    import requests as _req_lp, base64 as _b64_lp
                    _r = _req_lp.get(get_audio_url(file_id), timeout=8)
                    if _r.status_code == 200:
                        st.session_state[_lp_cache_key] = _b64_lp.b64encode(_r.content).decode()
                except:
                    pass
            if st.session_state.get(_lp_cache_key):
                import base64 as _b64_lp2
                st.audio(_b64_lp2.b64decode(st.session_state[_lp_cache_key]), format="audio/mp3")
            else:
                st.audio(get_audio_url(file_id))
        else:
            st.warning(f"⚠️ 找不到音檔：{lp_num}（key={file_key}）")

        already_lp = st.session_state.get("show_analysis", False)
        opt_cols   = st.columns(2)
        for oi, opt_row in enumerate(lp_opts):
            opt_sym = str(opt_row.get("KK符號", "")).strip()
            opt_label = ["A","B","C","D"][oi]
            opt_btn_key = f"lp_opt_{st.session_state.q_idx}_{oi}"
            col = opt_cols[oi % 2]
            # 顯示結果時加上顏色
            if already_lp:
                if opt_label == lp_correct_opt:
                    col.success(f"**{opt_label}）{opt_sym}** ✅")
                else:
                    col.markdown(f"**{opt_label}）{opt_sym}**")
            else:
                if col.button(f"{opt_label}）{opt_sym}", key=opt_btn_key, use_container_width=True):
                    is_lp_ok = (opt_label == lp_correct_opt)
                    try:
                        import time as _tlp
                        sb_lp  = get_supabase()
                        en_lp  = _to_en_logs({
                            "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                            "姓名":    st.session_state.user_name,
                            "分組":    st.session_state.group_id,
                            "題目ID":  lp_qid,
                            "結果":    "✅" if is_lp_ok else "❌",
                            "學生答案": opt_sym,
                            "分數":    "",
                            "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                        })
                        _insert_log(sb_lp, en_lp)
                        _tlp.sleep(0.3)
                        st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                        # logs快取由ttl=60自動過期
                    except Exception as _e_lp:
                        st.error(f"寫入失敗：{_e_lp}")
                    st.session_state.update({
                        "current_res":  "✅ 正確！" if is_lp_ok else f"❌ 錯誤！正確答案：{lp_correct}",
                        "show_analysis": True
                    })
                    st.rerun()

        if already_lp:
            res = st.session_state.get("current_res", "")
            if "✅" in res:
                st.success(res)
            else:
                st.error(res)
            lp_analysis = str(q.get("解析") or "").strip()
            if lp_analysis:
                st.info(f"📝 {lp_analysis}")

    elif is_reading_mcq:
        # ── 閱讀單句題 ──────────────────────────────────────────────────────
        rm_passage = str(q.get("答案") or "").strip()
        rm_question = str(q.get("題目") or "").strip()
        rm_correct  = str(q.get("正確選項列出") or "").strip().upper()
        rm_analysis = str(q.get("解析") or "").strip()
        rm_trans    = str(q.get("翻譯") or "").strip()
        rm_group    = str(q.get("題組") or "").strip()
        rm_image    = str(q.get("圖片") or "").strip()

        # 題組：算出本題是這篇文章的第幾小題（依 quiz_list 順序）
        if rm_group:
            _grp_idx = [i for i, _qq in enumerate(st.session_state.quiz_list)
                        if str(_qq.get("題組") or "").strip() == rm_group]
            _grp_pos = _grp_idx.index(st.session_state.q_idx) + 1 if st.session_state.q_idx in _grp_idx else 1
            _grp_paper = str(q.get("卷別") or "").strip()
            _grp_src = "・".join([v for v in [str(q.get("考卷年度") or "").strip(), str(q.get("學校") or "").strip(),
                                             (_grp_paper + "卷") if _grp_paper else ""] if v])
            st.caption(f"📖 閱讀題組{('（' + _grp_src + '）') if _grp_src else ''}　本篇第 {_grp_pos} / {len(_grp_idx)} 題")

        # V2.9.543：閱讀限時（同一題組共用一個計時；沒有題組的題目每題各自計時）
        _rm_lim = 0 if (_practice_mode or _race_mode) else _task_time_limits(st.session_state.get("current_task_name", ""))[1]
        if _rm_lim and not st.session_state.get('show_analysis') and _qt_timer(f"rm|{rm_group or st.session_state.q_idx}", _rm_lim):
            st.session_state.update({
                "current_res": f"⏰ {'本篇' if rm_group else ''}時間到！正確答案：{rm_correct}",
                "show_analysis": True,
                f"rm_choice_{st.session_state.q_idx}": "",
            })
            _log_timeout(q, _rm_lim)
            st.rerun()

        # V2.9.598：每一小題限時 180 秒（競賽模式除外）；V2.9.619：每篇第 1 小題 300 秒
        _rq_first = (not rm_group) or _grp_pos == 1
        _rq_lim = 0 if _race_mode else (RM_Q_FIRST_LIMIT if _rq_first else RM_Q_LIMIT)
        if _rq_lim and not st.session_state.get('show_analysis') and _qt_timer(
                f"rq|{st.session_state.q_idx}", _rq_lim, "本題剩餘時間（含讀文章）" if _rq_first else "本題剩餘時間"):
            st.session_state.update({
                "current_res": f"⏰ 本題時間到（{_rq_lim} 秒）！正確答案：{rm_correct}",
                "show_analysis": True,
                f"rm_choice_{st.session_state.q_idx}": "",
            })
            _log_timeout(q, _rq_lim)
            st.rerun()

        st.markdown(RM_PASSAGE_CSS, unsafe_allow_html=True)

        # V2.9.545：字體大小（手機上無法用手指放大時使用；選一次後整個作答都沿用）
        _RM_FONT_LV = {"A−": 0.9, "A": 1.0, "A＋": 1.3, "A＋＋": 1.6}
        if st.session_state.get("rm_font_lvl") not in _RM_FONT_LV:
            _saved_lv = st.session_state.get("_rm_font_saved", "A")
            st.session_state["rm_font_lvl"] = _saved_lv if _saved_lv in _RM_FONT_LV else "A"
        st.radio("🔠 字體大小", list(_RM_FONT_LV.keys()), horizontal=True, key="rm_font_lvl")
        st.session_state["_rm_font_saved"] = st.session_state.get("rm_font_lvl", "A")
        _rm_fs = _RM_FONT_LV.get(st.session_state.get("rm_font_lvl", "A"), 1.0)
        st.markdown(f"""<style>
        .st-key-rm_area .rm-passage {{ font-size:calc(1.1rem * {_rm_fs}) !important; }}
        .st-key-rm_area .rm-passage table {{ font-size:.9em !important; }}
        .st-key-rm_area [data-testid="stMarkdownContainer"] p,
        .st-key-rm_area [data-testid="stMarkdownContainer"] li {{ font-size:calc(1.1rem * {_rm_fs}) !important; line-height:1.6 !important; }}
        .st-key-rm_area div[data-testid="stButton"] button p {{ font-size:calc(1.1rem * {_rm_fs}) !important; }}
        .st-key-rm_area div[data-testid="stButton"] button {{ height:auto !important; min-height:2.6rem; padding-top:.45rem; padding-bottom:.45rem; justify-content:flex-start; }}
        .st-key-rm_area div[data-testid="stButton"] button * {{ white-space:normal !important; overflow:visible !important;
            text-overflow:clip !important; overflow-wrap:anywhere; text-align:left !important; max-width:100% !important; }}
        </style>""", unsafe_allow_html=True)
        _rm_area = st.container(key="rm_area")

        # 電腦/平板：左文右題；手機：上下排（側欄「裝置類型」）
        if st.session_state.get('mcq_cols', 2) == 2 and (rm_passage or rm_image):
            _rm_left, _rm_right = _rm_area.columns([1.1, 1])
        else:
            _rm_left = _rm_right = _rm_area.container()

        with _rm_left:
            if rm_passage:
                st.markdown(_rm_passage_html(rm_passage), unsafe_allow_html=True)
            if rm_image:
                _img = _get_reading_image(rm_image)
                if _img:
                    st.image(_img, caption="點圖片右上角可放大")
                else:
                    st.warning(f"⚠️ 圖片讀取失敗：{rm_image}（請確認檔名正確，且已放在「0000-閱讀圖片」資料夾）")

        with _rm_right:
            # 顯示題目（底線空格要跳脫，否則會被 Markdown 當成斜體；允許 <u> 標底線）
            st.markdown(f"**{rm_question.replace('_', chr(92) + '_')}**", unsafe_allow_html=True)

            # 選項按鈕 A-D：題組照原卷順序，其餘隨機排列
            _rm_answered = st.session_state.get('show_analysis', False)
            _rm_order_key = f"rm_order_{st.session_state.q_idx}"
            _rm_choice_key = f"rm_choice_{st.session_state.q_idx}"
            if _rm_order_key not in st.session_state:
                import random as _rrm
                _rm_ord = ["A","B","C","D"]
                if not rm_group:
                    _rrm.shuffle(_rm_ord)
                st.session_state[_rm_order_key] = _rm_ord
            rm_order = st.session_state[_rm_order_key]
            rm_cols = st.columns(1 if st.session_state.get('mcq_cols', 2) == 1 or rm_group else 2)
            for _i, _opt in enumerate(rm_order):
                _opt_text = str(q.get(f"選項{_opt}") or "").strip()
                if _opt_text:
                    _btn_label = f"({_opt}) {_opt_text}"
                    if _rm_answered:
                        if _opt == rm_correct:
                            _btn_label = "✅ " + _btn_label
                        elif _opt == st.session_state.get(_rm_choice_key):
                            _btn_label = "❌ " + _btn_label
                    if rm_cols[_i % len(rm_cols)].button(_btn_label, key=f"rm_{_opt}",
                                               use_container_width=True,
                                               disabled=_rm_answered):
                        _is_ok = (_opt.upper() == rm_correct.upper()) if rm_correct else False
                        st.session_state.update({
                            "current_res": "✅ 正確！" if _is_ok else f"❌ 錯誤！正確答案：{rm_correct}",
                            "show_analysis": True,
                            _rm_choice_key: _opt,
                        })
                        try:
                            import time as _time
                            sb_w   = get_supabase()
                            en_row = _to_en_logs({
                                "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                                "姓名":    st.session_state.user_name,
                                "分組":    st.session_state.group_id,
                                "題目ID":  q.get('題目ID', 'N/A'),
                                "結果":    "練習" if st.session_state.get("practice_mode") else ("✅" if _is_ok else "❌"),
                                "學生答案": _opt,
                                "分數":    "",
                                "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                            })
                            _insert_log(sb_w, en_row)
                            _time.sleep(0.3)
                            st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                            # logs快取由ttl=60自動過期
                        except Exception as e:
                            st.error(f"❌ 寫入失敗：{e}")
                        st.rerun()

            if _rm_answered:
                st.warning(st.session_state.get('current_res', ''))
                if rm_analysis:
                    st.info(f"📝 解析：{rm_analysis}")
                if rm_trans:
                    st.caption(f"🈶 翻譯：{rm_trans}")

    elif is_reading:
        st.markdown("#### 🎤 請朗讀以下英文句子：")
        read_text = str(q.get("朗讀句子") or q.get("英文句子") or q.get("英文答案") or "").strip()
        st.markdown(
            f"<div style='font-size:1.5rem; font-weight:600; padding:16px; "
            f"background:var(--color-background-secondary); border-radius:8px; "
            f"letter-spacing:0.03em;'>{read_text}</div>",
            unsafe_allow_html=True
        )
        st.write("")

        # 若已有評分，先顯示分數、TTS 和重錄提示
        if st.session_state.get('show_analysis') and is_reading:
            st.warning(st.session_state.current_res)

            # 播放學生版和標準版
            tts_stu = st.session_state.get('tts_student')
            tts_std = st.session_state.get('tts_standard')
            stt_shown = st.session_state.get('stt_text_shown', '')

            if stt_shown and not tts_stu:
                st.markdown(f"**🎤 AI 認為你說的內容：** `{stt_shown}`")
            if tts_stu or tts_std:
                import base64, io
                if tts_stu:
                    st.markdown(f"**🎤 AI 認為你說的內容：** `{stt_shown}`")
                    st.audio(io.BytesIO(base64.b64decode(tts_stu)), format="audio/mpeg")
                if tts_std:
                    st.markdown("**📢 標準發音：**")
                    st.audio(io.BytesIO(base64.b64decode(tts_std)), format="audio/mpeg")

            if st.session_state.get('show_analysis') and is_reading and _quick_mode:
                st.caption("👇 按「下一題」繼續，或按「🎙️ 重錄」再唸一次")
            elif st.session_state.get('show_analysis') and is_reading:
                st.caption("👇 如想提高成績，可重新錄音（系統自動評分）")
            else:
                st.caption("👇 點擊下方按鈕開始錄音")

        # 放大錄音按鈕的 CSS
        st.markdown("""
            <style>
            [data-testid="stAudioInput"] {
                margin: 8px 0 16px 0;
            }
            </style>
        """, unsafe_allow_html=True)

        # 麥克風一直顯示（不管有沒有評分過）
        if st.session_state.get("rd_batch_mode"):
            audio_data = None
            _rd_batch_record(q, read_text)
        else:
            audio_data = st.audio_input("🎙️ 錄音", key=f"audio_{st.session_state.q_idx}_{st.session_state.get(f'rd_rec_n_{st.session_state.q_idx}', 0)}")

        if audio_data:
            _scored_key = f"audio_scored_{st.session_state.q_idx}"
            try:
                _audio_hash = hash(audio_data.getvalue()[:200])
            except:
                _audio_hash = id(audio_data)
            if st.session_state.get(_scored_key) != _audio_hash:
                # 新的錄音，自動評分
                st.session_state[_scored_key] = _audio_hash
                with st.spinner("🔄 評分中，請稍候..."):
                    try:
                        import openai
                        openai.api_key = st.secrets["OPENAI_API_KEY"]

                        # Step 1：Whisper STT
                        audio_data.seek(0)
                        transcript = openai.audio.transcriptions.create(
                            model="whisper-1",
                            file=("audio.wav", audio_data, "audio/wav"),
                            language="en"
                        )
                        stt_text = transcript.text.strip()
                        # 去除標點再比對，避免影響評分
                        read_text_clean = re.sub(r'[.,?!:;\'\"()\-]', '', read_text).strip()
                        stt_text_clean  = re.sub(r'[.,?!:;\'\"()\-]', '', stt_text).strip()

                        # Step 2：GPT-4o-mini 評分（V2.9.590：唸得和句子一模一樣就直接 100 分，不用再等 AI）
                        client = openai.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                        _rd_norm = lambda t: " ".join(t.lower().split())
                        if stt_text_clean and _rd_norm(stt_text_clean) == _rd_norm(read_text_clean):
                            score_resp = None
                        else:
                          score_resp = client.chat.completions.create(
                            model="gpt-4o-mini",
                            max_tokens=10,
                            messages=[{
                                "role": "user",
                                "content": (
                                    f"You are an English pronunciation evaluator for students.\n"
                                    f"Standard sentence: \"{read_text_clean}\"\n"
                                    f"Student said (transcribed): \"{stt_text_clean}\"\n"
                                    f"Ignore punctuation differences when comparing. "
                                    f"Score accuracy and completeness from 0 to 100. "
                                    f"Reply with ONLY a single integer, nothing else."
                                )
                            }]
                        )
                        score_raw = score_resp.choices[0].message.content.strip() if score_resp is not None else "100"
                        score = max(0, min(100, int(re.sub(r'[^0-9]', '', score_raw) or '0')))

                        if score >= 90:
                            result_display = f"✅ 優秀！{score} 分"
                        elif score >= 70:
                            result_display = f"🟡 不錯！{score} 分"
                        elif score >= 50:
                            result_display = f"🟠 需加強 {score} 分"
                        else:
                            result_display = f"❌ 請再試試 {score} 分"

                        # TTS：產生學生版和標準版音檔，存為 base64 避免 rerun 後 bytes 失效
                        import base64
                        # V2.9.590：快速答題不產生示範音檔（直接看分數）；其他模式兩個音檔同時產生
                        tts_stu_raw = tts_std_raw = None
                        if not _quick_mode:
                            from concurrent.futures import ThreadPoolExecutor as _RdPool
                            _rd_tts = lambda v, t: client.audio.speech.create(model="tts-1", voice=v, input=t).content if t else None
                            with _RdPool(max_workers=2) as _rdp:
                                _f_stu = _rdp.submit(_rd_tts, "alloy", stt_text)
                                _f_std = _rdp.submit(_rd_tts, "nova", read_text)
                                tts_stu_raw, tts_std_raw = _f_stu.result(), _f_std.result()

                        st.session_state.update({
                            "current_res":    result_display,
                            "show_analysis":  True,
                            "tts_student":    base64.b64encode(tts_stu_raw).decode() if tts_stu_raw else None,
                            "tts_standard":   base64.b64encode(tts_std_raw).decode() if tts_std_raw else None,
                            "stt_text_shown": stt_text
                        })
                        _rd_result_add(st.session_state.q_idx, read_text, stt_text, score)

                        # 寫入 Log（每次送出都記一筆）
                        log_data = pd.DataFrame([{
                            "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                            "姓名":    st.session_state.user_name,
                            "分組":    st.session_state.group_id,
                            "題目ID":  q.get('題目ID', 'N/A'),
                            "結果":    "🎤 朗讀",
                            "學生答案": stt_text,
                            "分數":    score,
                            "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                        }])
                        st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                        append_to_sheet("logs", log_data)
                        # logs快取由ttl=60自動過期
                        st.rerun()

                    except Exception as e:
                        st.error(f"❌ 評分失敗：{e}")

    elif is_vocab:
        # ── 單字重組題型 ──────────────────────────────────────────────────
        import random as _random, string as _string

        word     = str(q.get("英文單字") or "").strip()
        meaning  = str(q.get("中文意思") or "").strip()
        _word_parts = word.strip().split()

        if not word:
            st.error(f"⚠️ 拼單字題目無英文單字，題目欄位：{list(q.keys())[:10]}")
            st.stop()
        task_mode    = q.get("_vocab_mode", "自選")
        use_timer    = 0 if (_typing_mode or _ec_mode) else int(q.get("_vocab_timer", 0) or 0)
        if use_timer > 0:
            use_timer = VT_Q_LIMIT   # V2.9.599：一律 120 秒（舊任務存的 60 秒也改用 120）
        extra_letters= int(q.get("_vocab_extra", 0)) if q.get("_vocab_extra") is not None else 0


        if not _replay_mode and not _ec_mode:
            st.markdown(f"<div style=\'font-size:1.3rem;font-weight:600;padding:12px;background:var(--color-background-secondary);border-radius:8px;\'>📖 {meaning}</div>", unsafe_allow_html=True)

        st.write("")

        # 若進入題目時 show_analysis 殘留但尚未作答，強制清除（多次打字練習模式跳過）
        if not _typing_mode:
            _kb_key = f"vocab_kb_{st.session_state.q_idx}"
            _ans_key_check = f"vocab_ans_{st.session_state.q_idx}"
            _has_ans = bool(st.session_state.get(_kb_key, "")) or bool(st.session_state.get(_ans_key_check, [])) or bool(st.session_state.get("current_res", ""))
            if st.session_state.get("show_analysis") and not _has_ans:
                st.session_state["show_analysis"]    = False
                st.session_state["current_res"]      = ""
                st.session_state["vocab_start_time"] = None
                st.session_state["vocab_q_idx"]      = None
                st.rerun()

        # 限時倒數（多次打字練習模式下不限時）
        if use_timer > 0 and not _typing_mode:
            # V2.9.599：改用每秒更新的倒數（_qt_timer）
            if _qt_timer(f"vt|{st.session_state.q_idx}", use_timer) and not st.session_state.get("show_analysis"):
                st.session_state.update({"current_res": f"⏰ 時間到！答案是：{word}", "show_analysis": True})
                _timeout_ans = "".join(st.session_state.get(f"vocab_ans_{st.session_state.q_idx}", [])) or st.session_state.get(f"vocab_kb_{st.session_state.q_idx}", "")
                st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                append_to_sheet("logs", pd.DataFrame([{"時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name, "分組": st.session_state.group_id, "題目ID": q.get("題目ID","N/A"), "結果": "❌", "學生答案": _timeout_ans, "分數": "", "任務名稱": st.session_state.get("current_task_name",""), "作答秒數": st.session_state.get(f"_q_start_time_{st.session_state.q_idx}") and round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))}]))
                # logs快取由ttl=60自動過期
                st.rerun()

        if not _replay_mode:
            # 模式切換
            if task_mode in ("自選", "學生自選"):
                _vm_saved = st.session_state.get("_vocab_mode_saved", "🔤 拆字母")
                if _vm_saved not in ["🔤 拆字母", "⌨️ 鍵盤"]:
                    _vm_saved = "🔤 拆字母"
                vocab_mode = st.radio(
                    "輸入模式",
                    ["🔤 拆字母", "⌨️ 鍵盤"],
                    horizontal=True,
                    key="vocab_mode_global",
                    disabled=st.session_state.get("show_analysis", False),
                    index=["🔤 拆字母", "⌨️ 鍵盤"].index(_vm_saved)
                )
                # 儲存最新選擇到獨立 key，rerun 後不會被 widget 重置
                st.session_state["_vocab_mode_saved"] = vocab_mode
                # 模式切換時清除另一模式的輸入記錄
                _prev_mode = st.session_state.get("_vocab_prev_mode")
                if _prev_mode and _prev_mode != vocab_mode:
                    _q = st.session_state.q_idx
                    if vocab_mode == "⌨️ 鍵盤":
                        st.session_state[f"vocab_ans_{_q}"] = []
                        st.session_state[f"vocab_used_{_q}"] = []
                    elif vocab_mode == "🔤 拆字母":
                        st.session_state[f"vocab_kb_{_q}"] = ""
                st.session_state["_vocab_prev_mode"] = vocab_mode
            else:
                vocab_mode = "🔤 拆字母" if task_mode == "拆字母" else "⌨️ 鍵盤"
            if not vocab_mode:
                vocab_mode = "🔤 拆字母"

        # ── 英選中模式：顯示英文單字 + 4 個中文選項 ──────────────────────────
        if not _replay_mode and _ec_mode:
            _ec_key = f"vocab_ec_opts_{st.session_state.q_idx}"
            if _ec_key not in st.session_state:
                _correct_cn = meaning
                _cur_unit    = str(q.get("單元", "")).strip()
                _cur_version = str(q.get("版本", "")).strip()
                _pool_same_unit = []
                _pool_same_version = []
                _pool_all = []
                try:
                    if "單元" in df_v.columns:
                        _pool_same_unit = df_v[
                            (df_v["單元"].astype(str).str.strip() == _cur_unit) &
                            (df_v["中文意思"].astype(str).str.strip() != _correct_cn)
                        ]["中文意思"].astype(str).str.strip().unique().tolist()
                    if "版本" in df_v.columns:
                        _pool_same_version = df_v[
                            (df_v["版本"].astype(str).str.strip() == _cur_version) &
                            (df_v["中文意思"].astype(str).str.strip() != _correct_cn)
                        ]["中文意思"].astype(str).str.strip().unique().tolist()
                    _pool_all = df_v[
                        df_v["中文意思"].astype(str).str.strip() != _correct_cn
                    ]["中文意思"].astype(str).str.strip().unique().tolist()
                except Exception:
                    pass
                _pool_same_unit = [c for c in _pool_same_unit if c]
                _pool_same_version = [c for c in _pool_same_version if c]
                _pool_all = [c for c in _pool_all if c]

                _distractors = []
                _random.shuffle(_pool_same_unit)
                _distractors.extend(_pool_same_unit[:3])
                if len(_distractors) < 3:
                    _remaining = [c for c in _pool_same_version if c not in _distractors]
                    _random.shuffle(_remaining)
                    _distractors.extend(_remaining[:3 - len(_distractors)])
                if len(_distractors) < 3:
                    _remaining2 = [c for c in _pool_all if c not in _distractors]
                    _random.shuffle(_remaining2)
                    _distractors.extend(_remaining2[:3 - len(_distractors)])

                _ec_options = [_correct_cn] + _distractors[:3]
                _random.shuffle(_ec_options)
                st.session_state[_ec_key] = _ec_options

            _ec_options = st.session_state[_ec_key]
            st.markdown(f"## {word}")
            st.caption("請選出正確的中文意思")

            if not st.session_state.get("show_analysis"):
                for _opt_idx, _opt in enumerate(_ec_options):
                    if st.button(_opt, key=f"ec_opt_{st.session_state.q_idx}_{_opt_idx}", use_container_width=True):
                        is_ok = (_opt.strip() == meaning.strip())
                        if _typing_mode:
                            _tc_key_ec = f"_typing_correct_{st.session_state.q_idx}"
                            _tc_now_ec = int(st.session_state.get(_tc_key_ec, 0))
                            if is_ok:
                                _tc_now_ec += 1
                                st.session_state[_tc_key_ec] = _tc_now_ec
                                st.toast(f"✅ 正確！{_tc_now_ec}/{_typing_target} 次")
                            else:
                                st.toast("❌ 錯誤，繼續練習")
                            st.session_state.pop(_ec_key, None)
                            append_to_sheet("logs", pd.DataFrame([{
                                "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name,
                                "分組": st.session_state.group_id, "題目ID": q.get('題目ID', 'N/A'),
                                "結果": "✅" if is_ok else "❌", "學生答案": _opt,
                                "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                            }]))
                            st.rerun()
                        else:
                            st.session_state.update({
                                "current_res": "✅ 正確！" if is_ok else f"❌ 錯誤！正確答案：{meaning}",
                                "show_analysis": True
                            })
                            append_to_sheet("logs", pd.DataFrame([{
                                "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name,
                                "分組": st.session_state.group_id, "題目ID": q.get('題目ID', 'N/A'),
                                "結果": "練習" if st.session_state.get("practice_mode") else ("✅" if is_ok else "❌"),
                                "學生答案": _opt,
                                "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                            }]))
                            st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                            st.rerun()

        if not _replay_mode and not _ec_mode:
            # 初始化字母池（pool_key 含干擾字數，設定改變時自動重建）
            pool_key = f"vocab_pool_{st.session_state.q_idx}_{extra_letters}"
            if pool_key not in st.session_state:
                # 清除同題目舊的 pool（不同干擾字數的）
                for _k in [k for k in st.session_state if k.startswith(f"vocab_pool_{st.session_state.q_idx}_")]:
                    if _k != pool_key:
                        del st.session_state[_k]
                _clean_word = _clean_vocab(word)
                # 多單字提示：顯示每個字的字母數
                _word_parts = word.strip().split()
                if len(_word_parts) > 1:
                    _hint = " + ".join([f"{len(_clean_vocab(p))}字母" for p in _word_parts])
                    st.caption(f"💡 提示：共 {len(_word_parts)} 個字（{_hint}），字母池已去除空格")
                letters = list(_clean_word)
                _random.shuffle(letters)
                candidates = [c for c in _string.ascii_uppercase if c not in _clean_word]
                extra = _random.sample(candidates, min(extra_letters, len(candidates)))
                all_letters = letters + extra
                _random.shuffle(all_letters)
                st.session_state[pool_key] = all_letters
            letter_pool = st.session_state[pool_key]

            ans_key_v = f"vocab_ans_{st.session_state.q_idx}"
            if ans_key_v not in st.session_state:
                st.session_state[ans_key_v] = []

            # ── 拆字母模式 ────────────────────────────────────────────────────
            # V2.9.605：字母區是 st.fragment，按鈕用 on_click 改狀態 → 點字母只重畫這一塊，不再整頁重跑兩次
            if "拆字母" in vocab_mode:
                def _vl_pick(_ak, _uk, _i, _ltr):
                    _u = list(st.session_state.get(_uk, []))
                    if _i in _u:
                        return
                    st.session_state[_ak] = list(st.session_state.get(_ak, [])) + [_ltr]
                    st.session_state[_uk] = _u + [_i]

                def _vl_back(_ak, _uk):
                    _a = list(st.session_state.get(_ak, []))
                    if not _a:
                        return
                    _removed = _a.pop()
                    st.session_state[_ak] = _a
                    # 只有非空格才從 vocab_used 移除
                    if _removed != ' ':
                        _u = list(st.session_state.get(_uk, []))
                        if _u:
                            _u.pop()
                        st.session_state[_uk] = _u

                def _vl_clear(_ak, _uk):
                    st.session_state[_ak] = []
                    st.session_state[_uk] = []

                def _vl_space(_ak):
                    st.session_state[_ak] = list(st.session_state.get(_ak, [])) + [' ']

                @st.fragment
                def _vocab_letters_frag():
                    _qi = st.session_state.q_idx
                    _ak = f"vocab_ans_{_qi}"
                    _uk = f"vocab_used_{_qi}"
                    _done = st.session_state.get("show_analysis", False)
                    current_ans = st.session_state.get(_ak, [])
                    # 答案顯示區
                    if current_ans:
                        ans_display = "".join([
                            f"<span style='display:inline-block;padding:4px 10px;margin:2px;background:#4a90d9;color:white;border-radius:6px;font-size:1.3rem;font-weight:700;'>{c.lower()}</span>"
                            for c in current_ans
                        ])
                    else:
                        ans_display = "<span style='color:#aaa;font-size:1rem;'>點選下方字母</span>"
                    st.markdown(f"<div style='padding:10px;min-height:50px;background:#f0f4ff;border-radius:8px;'>{ans_display}</div>", unsafe_allow_html=True)

                    bc1, bc2, bc3 = st.columns(3)
                    bc1.button("⬅️ 退回一步", use_container_width=True, key=f"vb_back_{_qi}",
                               disabled=_done, on_click=_vl_back, args=(_ak, _uk))
                    bc2.button("🗑️ 全部清除", use_container_width=True, key=f"vb_clear_{_qi}",
                               disabled=_done, on_click=_vl_clear, args=(_ak, _uk))
                    # 多字單字才顯示空格鍵
                    if len(_word_parts) > 1:
                        bc3.button("␣ 空格", use_container_width=True, key=f"vb_space_{_qi}",
                                   disabled=_done, on_click=_vl_space, args=(_ak,))
                    if _done:
                        return

                    used_indices = set(st.session_state.get(_uk, []))
                    # 固定 8 欄，字母位置不移動，已選走的顯示灰色佔位
                    NUM_COLS = 8
                    cols_v = st.columns(NUM_COLS)
                    for i, ltr in enumerate(letter_pool):
                        col = cols_v[i % NUM_COLS]
                        if i in used_indices:
                            col.button("·", key=f"vl_{_qi}_{i}", use_container_width=True, disabled=True)
                        else:
                            col.button(ltr.lower(), key=f"vl_{_qi}_{i}", use_container_width=True,
                                       on_click=_vl_pick, args=(_ak, _uk, i, ltr))

                    # 選完正確字母數後自動對答（不計空格）→ 這時才整頁重跑一次
                    if word and len([c for c in current_ans if c != ' ']) >= len(_clean_vocab(word)):
                        is_ok = _clean_vocab("".join(current_ans)) == _clean_vocab(word)
                        _secs = st.session_state.get(f"_q_start_time_{_qi}") and round(__import__("time").time() - st.session_state.get(f"_q_start_time_{_qi}", __import__("time").time()))
                        if _typing_mode:
                            # 多次打字練習：計數，答對才累加，達標跳題
                            _tc_key2 = f"_typing_correct_{_qi}"
                            _tc_now  = int(st.session_state.get(_tc_key2, 0))
                            if is_ok:
                                _tc_now += 1
                                st.session_state[_tc_key2] = _tc_now
                            # 清除本次輸入，繼續練習（不設 show_analysis）
                            st.session_state[_ak] = []
                            st.session_state[_uk] = []
                            append_to_sheet("logs", pd.DataFrame([{"時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name, "分組": st.session_state.group_id, "題目ID": q.get("題目ID","N/A"), "結果": "✅" if is_ok else "❌", "學生答案": "".join(current_ans), "任務名稱": st.session_state.get("current_task_name",""), "作答秒數": _secs}]))
                            st.rerun()
                        else:
                            st.session_state.update({"current_res": "✅ 正確！" if is_ok else f"❌ 錯誤！正確答案：{word}", "show_analysis": True})
                            st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                            append_to_sheet("logs", pd.DataFrame([{"時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name, "分組": st.session_state.group_id, "題目ID": q.get("題目ID","N/A"), "結果": "練習" if st.session_state.get("practice_mode") else ("✅" if is_ok else "❌"), "學生答案": "".join(current_ans), "任務名稱": st.session_state.get("current_task_name",""), "作答秒數": _secs}]))
                            st.rerun()

                _vocab_letters_frag()

            # ── 鍵盤模式 ──────────────────────────────────────────────────────
            else:
                kb_ans = st.session_state.get(f"vocab_kb_{st.session_state.q_idx}", "")
                if not st.session_state.get("show_analysis"):
                    if _typing_mode:
                        # 多次打字練習用 chat_input（原生自動 focus，不需要點選）
                        _phys_val = st.chat_input("輸入答案後按 Enter...")
                    else:
                        # 一般鍵盤模式
                        _phys_key = f"vocab_phys_{st.session_state.q_idx}"
                        _phys_val = st.text_input(
                            "輸入答案後按 Enter",
                            key=_phys_key,
                            placeholder="在這裡輸入英文，按 Enter 直接送出...",
                        )
                        import streamlit.components.v1 as _components
                        # 手機不自動點選輸入框，免得系統鍵盤跳出把畫面推走（改用下方螢幕鍵盤）
                        # V2.9.626：跳到新的一題後，游標自動放進這一題的輸入格（找這一題自己的格子，最多重試 5 秒）；
                        #            內容每題不同，瀏覽器才會每題重新執行
                        if st.session_state.get('mcq_cols', 2) != 1:
                            _components.html(
                                "<script>/*q" + str(st.session_state.q_idx) + "_" + str(__import__("time").time()) + "*/"
                                "var sel='.st-key-" + _phys_key + " input',n=0;"
                                "function f(){try{var d=window.parent.document,el=d.querySelector(sel);"
                                "if(el&&!el.disabled){if(d.activeElement!==el){el.focus();}if(d.activeElement===el)return;}}catch(e){}"
                                "if(++n<35)setTimeout(f,150);}"
                                "setTimeout(f,50);</script>", height=0
                            )
                    if _phys_val:
                        # 第一次 Enter：直接轉大寫並送出（不需要第二次）
                        _phys_upper = _clean_vocab(_phys_val)
                        is_ok = _phys_upper == _clean_vocab(word)
                        if _typing_mode:
                            # 多次打字練習：計數，不設 show_analysis，清除輸入繼續
                            _tc_key2 = f"_typing_correct_{st.session_state.q_idx}"
                            _tc_now  = int(st.session_state.get(_tc_key2, 0))
                            if is_ok:
                                _tc_now += 1
                                st.session_state[_tc_key2] = _tc_now
                                st.toast(f"✅ 正確！{_tc_now}/{_typing_target} 次")
                            else:
                                st.toast(f"❌ 錯誤，繼續練習")
                            # 送出次數 +1（不論對錯），讓下次 render 產生新空白輸入框
                            _submit_key = f"_typing_submit_{st.session_state.q_idx}"
                            st.session_state[_submit_key] = int(st.session_state.get(_submit_key, 0)) + 1
                            st.session_state[f"vocab_kb_{st.session_state.q_idx}"] = ""
                            append_to_sheet("logs", pd.DataFrame([{
                                "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"),
                                "姓名": st.session_state.user_name,
                                "分組": st.session_state.group_id,
                                "題目ID": q.get("題目ID","N/A"),
                                "結果": "✅" if is_ok else "❌",
                                "學生答案": _phys_val.upper(),
                                "任務名稱": st.session_state.get("current_task_name",""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                            }]))
                            # logs快取由ttl=60自動過期
                            st.rerun()
                        else:
                            st.session_state[f"vocab_kb_{st.session_state.q_idx}"] = _phys_val.upper()
                            st.session_state.update({
                                "current_res": "✅ 正確！" if is_ok else f"❌ 錯誤！正確答案：{word}",
                                "show_analysis": True
                            })
                            _log_result = "練習" if st.session_state.get("practice_mode") else ("✅" if is_ok else "❌")
                            append_to_sheet("logs", pd.DataFrame([{
                                "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"),
                                "姓名": st.session_state.user_name,
                                "分組": st.session_state.group_id,
                                "題目ID": q.get("題目ID","N/A"),
                                "結果": _log_result,
                                "學生答案": _phys_val.upper(),
                                "任務名稱": st.session_state.get("current_task_name",""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                            }]))
                            st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                            # logs快取由ttl=60自動過期
                            st.rerun()

                    # 顯示已輸入的答案（螢幕鍵盤累積）
                    # V2.9.605：螢幕鍵盤也是 st.fragment + on_click，按鍵只重畫鍵盤區
                    def _kb_add(_kk, _ch):
                        st.session_state[_kk] = st.session_state.get(_kk, "") + _ch

                    def _kb_clr(_kk):
                        st.session_state[_kk] = ""

                    @st.fragment
                    def _vocab_kb_frag():
                        _qi = st.session_state.q_idx
                        _kk = f"vocab_kb_{_qi}"
                        if st.session_state.get("show_analysis"):
                            return
                        kb_ans = st.session_state.get(_kk, "")
                        if kb_ans:
                            st.markdown(f"<div style='font-size:1.4rem;letter-spacing:0.1em;padding:10px;background:#f0f4ff;border-radius:8px;'>{kb_ans}</div>", unsafe_allow_html=True)

                        _kb_row0, _kb_row1 = st.columns([3, 1])
                        _kb_row1.button("🗑️ 清除", key=f"kb_clear_{_qi}", use_container_width=True,
                                        on_click=_kb_clr, args=(_kk,))
                        keyboard_rows = [list("qwertyuiop"), list("asdfghjkl"), list("zxcvbnm")]
                        for row in keyboard_rows:
                            kb_cols = st.columns(len(row))
                            for i, k in enumerate(row):
                                kb_cols[i].button(k, key=f"kb_{_qi}_{k}{i}", use_container_width=True,
                                                  on_click=_kb_add, args=(_kk, k.upper()))
                        # 多字單字才顯示空格鍵
                        if len(_word_parts) > 1:
                            st.button("␣  空格", use_container_width=True, key=f"kb_space_{_qi}",
                                      on_click=_kb_add, args=(_kk, " "))
                        kb_current = st.session_state.get(_kk, "")
                        if word and len(kb_current) >= len(_clean_vocab(word)) and len(kb_current) > 0:
                            if st.button("✅ 檢查答案", type="primary", use_container_width=True, key=f"kb_check_{_qi}"):
                                is_ok = _clean_vocab(kb_current) == _clean_vocab(word)
                                st.session_state.update({"current_res": "✅ 正確！" if is_ok else f"❌ 錯誤！正確答案：{word}", "show_analysis": True})
                                _log_result = "練習" if st.session_state.get("practice_mode") else ("✅" if is_ok else "❌")
                                st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                                append_to_sheet("logs", pd.DataFrame([{"時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name, "分組": st.session_state.group_id, "題目ID": q.get("題目ID","N/A"), "結果": _log_result, "學生答案": kb_current, "任務名稱": st.session_state.get("current_task_name",""), "作答秒數": st.session_state.get(f"_q_start_time_{_qi}") and round(__import__("time").time() - st.session_state.get(f"_q_start_time_{_qi}", __import__("time").time()))}]))
                                st.rerun()

                    _vocab_kb_frag()

            # ── 多次打字練習模式：顯示進度條（答題交給下方字母池/鍵盤） ────
            if _typing_mode and is_vocab:
                _tc_key   = f"_typing_correct_{st.session_state.q_idx}"
                _tc_count = int(st.session_state.get(_tc_key, 0))
                st.markdown(f"⌨️ **多次打字練習** ｜ 已答對：**{_tc_count} / {_typing_target}** 次")
                st.progress(min(_tc_count / _typing_target, 1.0))


        # ── 多次撥放模式 ────────────────────────────────────────────────────
        if _replay_mode and is_vocab:
            import base64 as _b64, hashlib as _hl_rp
            _rp_hash     = _hl_rp.md5(word.encode()).hexdigest()[:8]
            _rp_tts_key  = f"_replay_tts_{st.session_state.q_idx}_{_rp_hash}"
            _rp_done_key = f"_replay_done_{st.session_state.q_idx}_{_rp_hash}"
            _rp_loop_done= int(st.session_state.get("replay_loop_done", 0))

            # 顯示英文和中文
            st.markdown(f"## 🔊 {word}")
            st.markdown(f"📖 {meaning}")
            st.markdown(f"🔁 每題播放：**{_replay_per_q}** 次　｜　循環：**{_rp_loop_done + 1} / {_replay_loops}**")
            st.divider()

            # 載入 TTS 男聲（只載入一次）
            # 清理 word：去除括號說明、全形空格等特殊字元
            _tts_word = word.replace('\u3000', ' ').replace('\xa0', ' ').strip()
            # 只取第一個括號前的內容（例如 "go (went)" → "go"）
            import re as _re_rp
            _tts_word = _re_rp.split(r'\s*[\(\（]', _tts_word)[0].strip() or _tts_word
            if not _tts_word:
                st.warning("⚠️ 此題單字欄位是空的，無法產生語音")
            elif not st.session_state.get(_rp_tts_key):
                with st.spinner("載入語音..."):
                    try:
                        import openai as _oai_rp
                        _cli_rp = _oai_rp.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                        _tm_rp = _cli_rp.audio.speech.create(model="tts-1", voice="onyx", input=_tts_word).content
                        st.session_state[_rp_tts_key] = _b64.b64encode(_tm_rp).decode()
                        st.rerun()
                    except Exception as _e_rp:
                        st.error(f"TTS 載入失敗（{_tts_word!r}）：{_e_rp}")
                        if st.button("🔄 重試", key=f"rp_retry_{st.session_state.q_idx}"):
                            st.rerun()

            if st.session_state.get(_rp_tts_key) and not st.session_state.get(_rp_done_key):
                _m_b64_rp = st.session_state[_rp_tts_key]
                import streamlit.components.v1 as _cv1_rp
                _cv1_rp.html(f"""
                <audio id="rp_audio_{st.session_state.q_idx}" src="data:audio/mpeg;base64,{_m_b64_rp}"
                       style="width:100%;display:block" controls></audio>
                <div id="rp_counter" style="font-size:1.1rem;margin-top:8px;">播放第 1 / {_replay_per_q} 次</div>
                <script>
                var a = document.getElementById('rp_audio_{st.session_state.q_idx}');
                var count = 0;
                var total = {_replay_per_q};
                a.playbackRate = 0.6;
                a.addEventListener('play', function() {{ a.playbackRate = 0.6; }});
                a.play();
                a.onended = function() {{
                    count++;
                    if (count < total) {{
                        document.getElementById('rp_counter').innerText = '播放第 ' + (count+1) + ' / ' + total + ' 次';
                        a.currentTime = 0;
                        a.playbackRate = 0.6;
                        a.play();
                    }} else {{
                        document.getElementById('rp_counter').innerText = '✅ 播放完成，跳下一題...';
                        // 找到上層頁面的「下一題」按鈕並 click
                        var btns = window.parent.document.querySelectorAll('button');
                        for (var i = 0; i < btns.length; i++) {{
                            if (btns[i].innerText.indexOf('下一題') >= 0) {{
                                btns[i].click();
                                break;
                            }}
                        }}
                    }}
                }};
                </script>
                """, height=90)

            def _rp_advance():
                st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                _quiz = st.session_state.get("quiz_list", [])
                _next_idx = st.session_state.q_idx + 1
                if _next_idx >= len(_quiz):
                    _rp_ld = int(st.session_state.get("replay_loop_done", 0)) + 1
                    st.session_state["replay_loop_done"] = _rp_ld
                    if _rp_ld >= _replay_loops:
                        st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "replay_mode": False})
                    else:
                        st.session_state.q_idx = 0
                        for _k in [k for k in list(st.session_state.keys()) if k.startswith("_replay_tts_") or k.startswith("_replay_done_")]:
                            del st.session_state[_k]
                else:
                    st.session_state.q_idx = _next_idx

            # 隱藏按鈕：JS 播完後自動 click
            _rp_btn_key = f"rp_auto_{st.session_state.q_idx}_{_rp_hash}"
            if st.button("⏭️ 下一題（自動/手動）", key=_rp_btn_key, use_container_width=False):
                _rp_advance()
                st.rerun()

        # 答對後播放 TTS（自然聲音 + 男聲）
        if st.session_state.get("show_analysis") and is_vocab:
            res = st.session_state.get("current_res", "")
            tts_key_f = f"vocab_tts_f_{st.session_state.q_idx}"
            tts_key_m = f"vocab_tts_m_{st.session_state.q_idx}"
            if "✅" in res:
                st.success(res)
                # 快速答題/英選中模式：不載入 TTS，直接顯示對錯結果
                if not _quick_mode and not _ec_mode:
                    if not st.session_state.get(tts_key_f) or not st.session_state.get(tts_key_m):
                        try:
                            import openai as _oai, base64 as _b64
                            _client = _oai.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                            if not st.session_state.get(tts_key_f):
                                tts_f = _client.audio.speech.create(model="tts-1", voice="nova", input=word).content
                                st.session_state[tts_key_f] = _b64.b64encode(tts_f).decode()
                            if not st.session_state.get(tts_key_m):
                                tts_m = _client.audio.speech.create(model="tts-1", voice="onyx", input=word).content
                                st.session_state[tts_key_m] = _b64.b64encode(tts_m).decode()
                            st.rerun()
                        except:
                            pass
                    if st.session_state.get(tts_key_f) or st.session_state.get(tts_key_m):
                        import base64 as _b64, io as _io
                        st.markdown(f"**🔊 {word}**")
                    _tc1, _tc2 = st.columns(2)
                    if st.session_state.get(tts_key_f):
                        _tc1.caption("🎵 自然聲音")
                        _audio_f = st.session_state[tts_key_f]
                        _tc1.markdown(f'''<audio controls playbackRate="0.5" style="width:100%">
                            <source src="data:audio/mpeg;base64,{_audio_f}" type="audio/mpeg">
                        </audio>
                        <script>
                        document.querySelectorAll("audio").forEach(a => {{ a.playbackRate = 0.5; }});
                        </script>''', unsafe_allow_html=True)
                    if st.session_state.get(tts_key_m):
                        _tc2.caption("🎵 男聲")
                        _audio_m = st.session_state[tts_key_m]
                        _tc2.markdown(f'''<audio controls style="width:100%">
                            <source src="data:audio/mpeg;base64,{_audio_m}" type="audio/mpeg">
                        </audio>
                        <script>
                        document.querySelectorAll("audio").forEach(a => {{ a.playbackRate = 0.5; }});
                        </script>''', unsafe_allow_html=True)
            else:
                st.warning(res)


    elif is_mcq:
        mcq_q   = str(q.get('單選題目') or q.get('中文題目') or '【無資料】')
        ans_key = str(q.get("單選答案") or "").strip()
        # 支援 (A)/(B)/(C)/(D) 格式：去除括號只保留字母
        import re as _re_mcq
        _ans_clean = _re_mcq.sub(r'[\(\)\s]', '', ans_key).upper()
        if _ans_clean in ("A", "B", "C", "D"):
            ans_key = _ans_clean
        already_answered = st.session_state.get('show_analysis', False) and not st.session_state.get('practice_mode', False) and not _race_mode

        # 解析選項（從獨立欄位或題目文字）
        mcq_full    = str(q.get('單選題目') or q.get('中文題目') or '')
        parsed_opts = {}
        for opt in ["A", "B", "C", "D"]:
            col_val = str(q.get(f"選項{opt}") or "").strip()
            if col_val and col_val not in ('nan', ''):
                parsed_opts[opt] = col_val
            else:
                next_opts = [o for o in ["A","B","C","D"] if o > opt]
                if next_opts:
                    # V2.9.634：選項到「下一個任何選項」或題目結尾為止（原本 C 一定要接 (D)，只有三個選項的題目 C 會不見）
                    pattern = rf'\(\s*{opt}\s*\)\s*(.*?)\s*(?=\(\s*[{"".join(next_opts)}]\s*\)|$)'
                else:
                    pattern = rf'\(\s*{opt}\s*\)\s*(.*?)$'
                m = re.search(pattern, mcq_full, re.DOTALL)
                parsed_opts[opt] = m.group(1).strip() if m else ""

        # 只顯示題目本文（不含選項），選項另外顯示在下方
        _q_body = re.split(r'\s*\(\s*A\s*\)', mcq_full)[0].strip()
        st.markdown(
            f"<div style='font-size:1.1rem; font-weight:600; padding:8px 0; white-space:pre-wrap;'>"
            f"題目：{_q_body}</div>",
            unsafe_allow_html=True
        )

        cols = st.columns(4)
        # 建立顯示用的打亂選項（每題進入固定，換題重洗）
        _mcq_order_key = f"mcq_order_{st.session_state.q_idx}"
        if _mcq_order_key not in st.session_state:
            import random as _rmc
            _orig_order = [o for o in ["A","B","C","D"] if parsed_opts.get(o,"")]
            _rmc.shuffle(_orig_order)
            st.session_state[_mcq_order_key] = _orig_order
        mcq_order = st.session_state[_mcq_order_key]

        # 建立「顯示標籤→原始選項」對照
        _display_labels = ["A","B","C","D"]
        _disp_to_orig   = {_display_labels[i]: mcq_order[i] for i in range(len(mcq_order))}
        _correct_display = next((d for d, o in _disp_to_orig.items() if o.upper() == ans_key.upper()), ans_key)
        _correct_text    = parsed_opts.get(ans_key.upper(), "")

        # V2.9.543：單選每題限時
        _mc_lim = 0 if (_practice_mode or _race_mode) else _task_time_limits(st.session_state.get("current_task_name", ""))[0]
        if _mc_lim and not already_answered and _qt_timer(f"mc|{st.session_state.q_idx}", _mc_lim):
            _mcq_written_key = f"mcq_written_{st.session_state.q_idx}"
            if not st.session_state.get(_mcq_written_key):
                st.session_state[_mcq_written_key] = True
                st.session_state.update({
                    "current_res": f"⏰ 時間到！正確答案：({_correct_display}) {_correct_text}",
                    "show_analysis": True,
                })
                _log_timeout(q, _mc_lim)
                st.rerun()

        # 顯示選項在題目下方（2欄）
        _n_cols = st.session_state.get('mcq_cols', 2)
        # V2.9.547：選項太長時自動換行，完整顯示
        st.markdown("""<style>
        .st-key-mc_area div[data-testid="stButton"] button { height:auto !important; min-height:2.6rem; padding-top:.45rem; padding-bottom:.45rem; justify-content:flex-start; }
        .st-key-mc_area div[data-testid="stButton"] button * { white-space:normal !important; overflow:visible !important;
            text-overflow:clip !important; overflow-wrap:anywhere; text-align:left !important; max-width:100% !important; }
        </style>""", unsafe_allow_html=True)
        _opt_cols = st.container(key="mc_area").columns(_n_cols)
        for i, orig_opt in enumerate(mcq_order):
            disp_label = _display_labels[i]
            opt_text   = parsed_opts.get(orig_opt, "")
            btn_label  = f"({disp_label}) {opt_text}" if opt_text else disp_label
            if _opt_cols[i % _n_cols].button(btn_label, key=f"mcq_{disp_label}",
                              use_container_width=True,
                              disabled=already_answered):
                # 防止重複寫入（同一題同一次只寫一次）
                _mcq_written_key = f"mcq_written_{st.session_state.q_idx}"
                if st.session_state.get(_mcq_written_key):
                    st.rerun()
                    break
                st.session_state[_mcq_written_key] = True
                is_ok = (orig_opt.upper() == ans_key.upper())
                _err_msg = f"❌ 錯誤！正確答案：({_correct_display}) {_correct_text}"
                # 競賽模式：不顯示對錯，直接跳下一題
                if _race_mode:
                    st.session_state.update({
                        "current_res": "✅" if is_ok else "❌",
                        "show_analysis": False
                    })
                st.session_state.update({
                    "current_res": "✅ 正確！" if is_ok else _err_msg,
                    "show_analysis": True
                })
                # 答錯不重複出題
                # 先寫入再 rerun，確保寫入完成
                write_ok = False
                write_err = ""
                try:
                    import time as _time
                    sb_w   = get_supabase()
                    en_row = _to_en_logs({
                        "時間":    get_now().strftime("%Y-%m-%d %H:%M:%S"),
                        "姓名":    st.session_state.user_name,
                        "分組":    st.session_state.group_id,
                        "題目ID":  q.get('題目ID', 'N/A'),
                        "結果":    "練習" if st.session_state.get("practice_mode") else ("✅" if is_ok else "❌"),
                        "學生答案": f"原始({orig_opt})→顯示({disp_label}) {parsed_opts.get(orig_opt, '')}",
                        "分數":    "",
                        "任務名稱": st.session_state.get("current_task_name", ""),
                        "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time())),
                    })
                    _insert_log(sb_w, en_row)
                    _time.sleep(0.5)  # 等 Supabase 確認寫入
                    write_ok = True
                    st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                    # logs快取由ttl=60自動過期
                except Exception as e:
                    write_err = str(e)
                if not write_ok:
                    st.error(f"❌ 寫入失敗：{write_err}")
                else:
                    st.rerun()
    else:
        # 題目標題（重組題，用 HTML 保留原始空格）
        reorg_q = str(q.get('重組中文題目') or q.get('中文題目') or '【無資料】')
        st.markdown(
            f"<div style='font-size:1.1rem; font-weight:600; padding:8px 0; white-space:pre-wrap;'>"
            f"題目：{reorg_q}</div>",
            unsafe_allow_html=True
        )
        ans_key = str(q.get("重組英文答案") or q.get("英文答案") or "").strip()

        # ── 多次打字練習進度條 ──────────────────────────────────────────────
        if _typing_mode:
            _tc_key_r2 = f"_typing_correct_{st.session_state.q_idx}"
            _tc_count_r2 = int(st.session_state.get(_tc_key_r2, 0))
            st.markdown(f"⌨️ **多次打字練習** ｜ 已答對：**{_tc_count_r2} / {_typing_target}** 次")
            st.progress(min(_tc_count_r2 / _typing_target, 1.0))

        # ── 多次撥放模式 ────────────────────────────────────────────────────
        if _replay_mode:
            import base64 as _b64_rr, hashlib as _hl_rr
            _rr_hash     = _hl_rr.md5(ans_key.encode()).hexdigest()[:8]
            _rr_tts_key  = f"_replay_tts_{st.session_state.q_idx}_{_rr_hash}"
            _rr_loop_done= int(st.session_state.get("replay_loop_done", 0))
            st.markdown(f"🔊 **多次撥放** ｜ 每題 **{_replay_per_q}** 次　｜　循環：**{_rr_loop_done + 1} / {_replay_loops}**")
            st.markdown(f"### {ans_key}")
            if not st.session_state.get(_rr_tts_key):
                with st.spinner("載入語音..."):
                    try:
                        import openai as _oai_rr
                        _cli_rr = _oai_rr.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                        _tm_rr = _cli_rr.audio.speech.create(model="tts-1", voice="onyx", input=ans_key).content
                        st.session_state[_rr_tts_key] = _b64_rr.b64encode(_tm_rr).decode()
                        st.rerun()
                    except Exception as _e_rr:
                        st.error(f"TTS 載入失敗：{_e_rr}")
            if st.session_state.get(_rr_tts_key):
                _m_b64_rr = st.session_state[_rr_tts_key]
                import streamlit.components.v1 as _cv1_rr
                _cv1_rr.html(f"""
                <audio id="rr_audio_{st.session_state.q_idx}" src="data:audio/mpeg;base64,{_m_b64_rr}"
                       style="width:100%;display:block" controls></audio>
                <div id="rr_counter" style="font-size:1.1rem;margin-top:8px;">播放第 1 / {_replay_per_q} 次</div>
                <script>
                var a = document.getElementById('rr_audio_{st.session_state.q_idx}');
                var count = 0; var total = {_replay_per_q};
                a.playbackRate = 0.6;
                a.addEventListener('play', function() {{ a.playbackRate = 0.6; }});
                a.play();
                a.onended = function() {{
                    count++;
                    if (count < total) {{
                        document.getElementById('rr_counter').innerText = '播放第 ' + (count+1) + ' / ' + total + ' 次';
                        a.currentTime = 0; a.playbackRate = 0.6; a.play();
                    }} else {{
                        document.getElementById('rr_counter').innerText = '✅ 播放完成，跳下一題...';
                        var btns = window.parent.document.querySelectorAll('button');
                        for (var i = 0; i < btns.length; i++) {{
                            if (btns[i].innerText.indexOf('下一題') >= 0) {{ btns[i].click(); break; }}
                        }}
                    }}
                }};
                </script>""", height=90)
            def _rr_advance():
                st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                _quiz_r = st.session_state.get("quiz_list", [])
                _next_r = st.session_state.q_idx + 1
                if _next_r >= len(_quiz_r):
                    _rr_ld = int(st.session_state.get("replay_loop_done", 0)) + 1
                    st.session_state["replay_loop_done"] = _rr_ld
                    if _rr_ld >= _replay_loops:
                        st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "replay_mode": False})
                    else:
                        st.session_state.q_idx = 0
                        for _k in [k for k in list(st.session_state.keys()) if k.startswith("_replay_tts_")]:
                            del st.session_state[_k]
                else:
                    st.session_state.q_idx = _next_r
            if st.button("⏭️ 下一題（自動/手動）", key=f"rr_next_{st.session_state.q_idx}", use_container_width=False):
                _rr_advance()
                st.rerun()

        # 重組題介面（多次撥放模式隱藏）
        if not _replay_mode:
            st.info(" ".join(st.session_state.ans) if st.session_state.ans else "請依序點選單字按鈕...")

            _reorder_done = st.session_state.get("show_analysis", False)
            c_ctrl = st.columns(2)
            if c_ctrl[0].button("⬅️ 🟠 退回一步", use_container_width=True, disabled=_reorder_done):
                if st.session_state.ans:
                    st.session_state.ans.pop()
                    st.session_state.used_history.pop()
                    st.rerun()
            if c_ctrl[1].button("🗑️ 🟠 全部清除", use_container_width=True, disabled=_reorder_done):
                st.session_state.update({"ans": [], "used_history": []})
                st.rerun()

            # 單字切分：數字+字母+縮寫視為一字，標點不列入
            # he's / I'm / it's / What's → 一個按鍵；90 → 一個按鍵；逗號句號 → 不顯示
            tk = re.findall(r"[A-Za-z0-9]+(?:['\u2018\u2019][A-Za-z0-9]+)*", ans_key)
            # 只在 shuf 不存在時初始化（不在答題途中強制重算）
            if not st.session_state.get('shuf'):
                st.session_state.shuf = tk.copy()
                random.shuffle(st.session_state.shuf)
            # shuf 和 tk 不一致時（題目不同），才重算
            elif set(st.session_state.shuf) != set(tk):
                st.session_state.shuf = tk.copy()
                st.session_state.ans  = []
                st.session_state.used_history = []
                random.shuffle(st.session_state.shuf)

            bs = st.columns(3)
            for i, t in enumerate(st.session_state.shuf):
                if i not in st.session_state.get('used_history', []):
                    if bs[i % 3].button(t, key=f"qb_{i}", use_container_width=True, disabled=_reorder_done):
                        st.session_state.ans.append(t)
                        st.session_state.used_history.append(i)
                        st.rerun()

            if len(st.session_state.ans) == len(tk) and not st.session_state.show_analysis:
                # 全部選完自動對答
                is_ok = clean_string_for_compare("".join(st.session_state.ans)) == clean_string_for_compare(ans_key)
                if _typing_mode:
                    _tc_key_r = f"_typing_correct_{st.session_state.q_idx}"
                    _tc_now_r = int(st.session_state.get(_tc_key_r, 0))
                    if is_ok:
                        _tc_now_r += 1
                        st.session_state[_tc_key_r] = _tc_now_r
                        st.toast(f"✅ 正確！{_tc_now_r}/{_typing_target} 次")
                    else:
                        st.toast(f"❌ 錯誤，繼續練習")
                    st.session_state.update({"ans": [], "used_history": []})
                    append_to_sheet("logs", pd.DataFrame([{
                        "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"), "姓名": st.session_state.user_name,
                        "分組": st.session_state.group_id, "題目ID": q.get('題目ID', 'N/A'),
                        "結果": "✅" if is_ok else "❌", "學生答案": " ".join(st.session_state.get("ans", [])),
                        "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                    }]))
                    # logs快取由ttl=60自動過期
                    st.rerun()
                else:
                    st.session_state.update({
                        "current_res": "✅ 正確！" if is_ok else f"❌ 錯誤！正確答案：{ans_key}",
                        "show_analysis": True
                    })
                    log_data = pd.DataFrame([{
                        "時間": get_now().strftime("%Y-%m-%d %H:%M:%S"),
                        "姓名": st.session_state.user_name,
                        "分組": st.session_state.group_id,
                        "題目ID": q.get('題目ID', 'N/A'),
                        "結果": "練習" if st.session_state.get("practice_mode") else ("✅" if is_ok else "❌"),
                        "學生答案": " ".join(st.session_state.get("ans", [])),
                        "任務名稱": st.session_state.get("current_task_name", ""), "作答秒數": round(__import__("time").time() - st.session_state.get(f"_q_start_time_{st.session_state.q_idx}", __import__("time").time()))
                    }])
                    st.session_state['answered_count'] = st.session_state.get('answered_count', 0) + 1
                    append_to_sheet("logs", log_data)
                    # logs快取由ttl=60自動過期
                    st.rerun()

    if st.session_state.get('show_analysis') and not is_reading and not is_reading_mcq and not is_listen_phon and not is_listen_sent:
        if not is_vocab:   # V2.9.600：單字重組的結果已在題目區顯示，不重複
            st.warning(st.session_state.current_res)
        # 重組題：顯示 TTS（男聲 + 自然聲音，0.8倍速）
        if not is_mcq and not is_vocab:
            _reorder_ans = str(q.get('重組英文答案') or q.get('英文答案') or '').strip()
            if _reorder_ans and not _quick_mode and not _typing_mode:
                _tts_f_key = f"reorder_tts_f_{st.session_state.q_idx}"
                _tts_m_key = f"reorder_tts_m_{st.session_state.q_idx}"
                if not st.session_state.get(_tts_f_key) or not st.session_state.get(_tts_m_key):
                    try:
                        import openai as _oai_r, base64 as _b64_r
                        _cli_r = _oai_r.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                        if not st.session_state.get(_tts_f_key):
                            _tts_f = _cli_r.audio.speech.create(model="tts-1", voice="nova", input=_reorder_ans).content
                            st.session_state[_tts_f_key] = _b64_r.b64encode(_tts_f).decode()
                        if not st.session_state.get(_tts_m_key):
                            _tts_m = _cli_r.audio.speech.create(model="tts-1", voice="onyx", input=_reorder_ans).content
                            st.session_state[_tts_m_key] = _b64_r.b64encode(_tts_m).decode()
                        st.rerun()
                    except:
                        pass
                if st.session_state.get(_tts_f_key) or st.session_state.get(_tts_m_key):
                    import base64 as _b64_r
                    st.markdown(f"**🔊 {_reorder_ans}**")
                    _tc1, _tc2 = st.columns(2)
                    if st.session_state.get(_tts_f_key):
                        _tc1.caption("🎵 自然聲音")
                        _tc1.markdown(f'<audio controls style="width:100%"><source src="data:audio/mpeg;base64,{st.session_state[_tts_f_key]}" type="audio/mpeg"></audio><script>document.querySelectorAll("audio").forEach(a=>{{a.playbackRate=0.8;}});</script>', unsafe_allow_html=True)
                    if st.session_state.get(_tts_m_key):
                        _tc2.caption("🎵 男聲")
                        _tc2.markdown(f'<audio controls style="width:100%"><source src="data:audio/mpeg;base64,{st.session_state[_tts_m_key]}" type="audio/mpeg"></audio><script>document.querySelectorAll("audio").forEach(a=>{{a.playbackRate=0.8;}});</script>', unsafe_allow_html=True)
        # 單選題：答題後一律顯示解析
        if is_mcq:
            mcq_analysis = str(q.get('解析') or q.get('單選解析') or '').strip()
            if mcq_analysis:
                # V2.9.635：選項打亂過時，先列出原題和原選項順序（解析裡的 (A)(B)(C) 是原題的代號）
                try:
                    import html as _h635
                    _seq635 = [o for o in "ABCD" if parsed_opts.get(o, "")]
                    if _seq635 and list(mcq_order) != _seq635:
                        _ol635 = "".join(
                            f"<div>{'✅' if o == ans_key.upper() else '　'} ({o}) {_h635.escape(parsed_opts[o])}</div>"
                            for o in _seq635)
                        st.markdown(
                            "<div style='border:1px solid #d0d7de;border-radius:8px;padding:8px 12px;margin:6px 0;'>"
                            "<div style='color:#666;font-size:.9rem;'>📋 原題（剛才的選項順序有打亂，解析裡的 (A)(B)(C) 指的是下面原題的順序）</div>"
                            f"<div style='font-weight:600;margin:4px 0;white-space:pre-wrap;'>{_h635.escape(_q_body)}</div>"
                            f"{_ol635}</div>", unsafe_allow_html=True)
                except Exception:
                    pass
                st.info(f"📝 解析：{mcq_analysis}")
    st.divider()
    _show_retry = (_practice_mode or (_quick_mode and is_reading)) and st.session_state.get('show_analysis', False)
    if _show_retry:
        c_nav = st.columns(3)
    else:
        c_nav = st.columns(2)

    def _clear_q():
        q_idx = st.session_state.q_idx
        st.session_state.update({
            "ans": [], "used_history": [], "shuf": [], "show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None,
            "tts_student": None, "tts_standard": None, "stt_text_shown": "",
        })
        # 清除計時器（用 pop 讓 key 不存在，下題重新計時）
        st.session_state.pop(f"_q_start_time_{q_idx}", None)
        # 清除選項順序快取和錄音評分快取
        for _ok in [f"mcq_order_{q_idx}", f"rm_order_{q_idx}", f"audio_scored_{q_idx}", f"mcq_written_{q_idx}",
                    f"vocab_tts_f_{q_idx}", f"vocab_tts_m_{q_idx}",
                    f"reorder_tts_f_{q_idx}", f"reorder_tts_m_{q_idx}"]:
            st.session_state.pop(_ok, None)
        # 清除該題目的所有 vocab pool（含新格式 vocab_pool_{q_idx}_{extra}）
        for k in list(st.session_state.keys()):
            if k.startswith(f"vocab_pool_{q_idx}") or k.startswith(f"ls_tts_{q_idx}") or k in [
                f"vocab_ans_{q_idx}", f"vocab_used_{q_idx}",
                f"vocab_kb_{q_idx}", f"vocab_tts_{q_idx}",
                f"ls_ans_{q_idx}", f"ls_used_{q_idx}", f"ls_shuf_{q_idx}",
                f"_typing_correct_{q_idx}", f"_typing_submit_{q_idx}", f"_replay_count_{q_idx}", f"_replay_tts_{q_idx}",
                f"vocab_ec_opts_{q_idx}"
            ]:
                st.session_state.pop(k, None)
        # V2.9.607：其他題目的語音（base64）也清掉，只留這一題和下一題（預先載入用），避免一節課下來越積越多
        _keep_ix = {str(q_idx), str(q_idx + 1)}
        for k in list(st.session_state.keys()):
            for _pf in ("lp_audio_", "ls_tts_", "vocab_tts_f_", "vocab_tts_m_", "reorder_tts_f_", "reorder_tts_m_",
                        "shadow_tts_f_", "shadow_tts_m_", "_replay_tts_"):
                if k.startswith(_pf):
                    if k[len(_pf):].split("_")[0] not in _keep_ix:
                        st.session_state.pop(k, None)
                    break


    # 快速答題模式：顯示對錯 1 秒後自動跳下一題（閱讀單句題例外：停下來看解析）
    if _quick_mode and not is_reading_mcq and not is_reading and st.session_state.get('show_analysis'):
        if st.session_state.get('_quick_shown'):
            # 已顯示結果，執行跳題
            st.session_state.pop('_quick_shown', None)
            _clear_q()
            if st.session_state.q_idx + 1 < len(st.session_state.quiz_list):
                st.session_state.q_idx += 1
                st.session_state.update({"show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None})
            else:
                st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "quick_mode": False})
            st.rerun()
        else:
            # 剛答完：標記，用 time.sleep(1) 讓畫面顯示結果後再跳
            st.session_state['_quick_shown'] = True
            # V2.9.623：萬一沒有自動跳題，學生可以自己按（按下去整頁重跑，上面就會跳到下一題）
            st.button("➡️ 下一題（沒有自動跳題時按這裡）", key=f"quick_next_fb_{st.session_state.q_idx}",
                      type="primary", use_container_width=True)
            import time as _tq; _tq.sleep(1)
            st.rerun()

    # 英選中模式：顯示對錯 1 秒後自動跳下一題
    if _ec_mode and is_vocab and st.session_state.get('show_analysis'):
        if st.session_state.get('_ec_shown'):
            st.session_state.pop('_ec_shown', None)
            _clear_q()
            if st.session_state.q_idx + 1 < len(st.session_state.quiz_list):
                st.session_state.q_idx += 1
                st.session_state.update({"show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None})
            else:
                st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "ec_mode": False})
            st.rerun()
        else:
            st.session_state['_ec_shown'] = True
            # V2.9.623：萬一沒有自動跳題，學生可以自己按
            st.button("➡️ 下一題（沒有自動跳題時按這裡）", key=f"ec_next_fb_{st.session_state.q_idx}",
                      type="primary", use_container_width=True)
            import time as _teq; _teq.sleep(1)
            st.rerun()

    # 多次打字練習達標：自動跳下一題
    if _typing_mode and is_vocab:
        _tc_key_nav = f"_typing_correct_{st.session_state.q_idx}"
        if int(st.session_state.get(_tc_key_nav, 0)) >= _typing_target:
            _clear_q()
            if st.session_state.q_idx + 1 < len(st.session_state.quiz_list):
                st.session_state.q_idx += 1
                st.session_state.update({"show_analysis": False, "current_res": "", "vocab_start_time": None, "vocab_q_idx": None})
            else:
                st.session_state.update({"quiz_loaded": False, "range_confirmed": False, "typing_mode": False, "_typing_mode_locked": False})
                st.success("🎉 多次打字練習完成！")
            st.rerun()

    # 練習模式對答後用3欄，其他用2欄
    # 所有題型都禁止回到上一題（練習模式例外）
    if st.session_state.q_idx > 0:
        if _practice_mode:
            if c_nav[0].button("⬅️ 上一題", use_container_width=True, key="prev_q_btn"):
                _clear_q()
                _prev_idx = st.session_state.q_idx - 1
                for _ok in [
                    f"mcq_order_{_prev_idx}", f"rm_order_{_prev_idx}",
                    f"audio_scored_{_prev_idx}", f"mcq_written_{_prev_idx}",
                    f"ls_ans_{_prev_idx}", f"ls_used_{_prev_idx}", f"ls_shuf_{_prev_idx}",
                    f"vocab_ans_{_prev_idx}", f"vocab_used_{_prev_idx}", f"ls_tts_{_prev_idx}"
                ]:
                    st.session_state.pop(_ok, None)
                st.session_state.q_idx = _prev_idx
                st.session_state.update({
                    "show_analysis": False, "current_res": "",
                    "ans": [], "used_history": [], "shuf": [],
                    "tts_student": None, "stt_text_shown": ""
                })
                st.rerun()
        else:
            c_nav[0].button("⬅️ 上一題", use_container_width=True, disabled=True)

    # 練習模式：對答後顯示「再練習一次」
    if _show_retry:
        if c_nav[1].button("🎙️ 重錄" if is_reading else "🔁 再練習一次", use_container_width=True, key="retry_q_btn"):
            _rdn = f"rd_rec_n_{st.session_state.q_idx}"
            st.session_state[_rdn] = st.session_state.get(_rdn, 0) + 1   # 換一個新的錄音元件
            # V2.9.599：這一題的限時（閱讀 180 秒／單字重組 120 秒）重新計算
            _dl = st.session_state.get("_qt_deadlines", {})
            for _k in [k for k in _dl if k.endswith(f"|rq|{st.session_state.q_idx}") or k.endswith(f"|vt|{st.session_state.q_idx}")]:
                _dl.pop(_k, None)
            _clear_q()
            st.session_state.update({
                "show_analysis": False, "current_res": "",
                "ans": [], "used_history": [], "shuf": [],
                "tts_student": None, "stt_text_shown": ""
            })
            st.rerun()
        nxt_col = c_nav[2]
    else:
        nxt_col = c_nav[1]

    nxt_label = "下一題 ➡️" if st.session_state.q_idx + 1 < len(st.session_state.quiz_list) else ("🏆 查看成績" if _race_mode else "🏁 結束練習")
    if st.session_state.get("rd_batch_mode") and st.session_state.q_idx + 1 >= len(st.session_state.quiz_list):
        nxt_label = "📊 全部錄完，開始評分"
    elif is_reading and st.session_state.q_idx + 1 >= len(st.session_state.quiz_list) and st.session_state.get("rd_results"):
        nxt_label = "🏁 結束，看結果"
    # Enter 鍵觸發下一題（非快速答題模式；快速答題的閱讀單句題也適用）
    if st.session_state.get("show_analysis") and (not _quick_mode or is_reading_mcq or is_reading):
        import streamlit.components.v1 as _cv1_nxt
        _cv1_nxt.html("""<script>
        window.parent.document.addEventListener('keydown', function _nxt(e){
            if(e.key === 'Enter' && !e.repeat){
                var btns = window.parent.document.querySelectorAll('button[kind="primary"]');
                for(var b of btns){
                    if(b.innerText.includes('下一題') || b.innerText.includes('結束練習') || b.innerText.includes('查看成績')){
                        b.click(); break;
                    }
                }
            }
        });
        </script>""", height=0)
    # 快速答題模式：不顯示下一題按鈕（自動跳題）；閱讀單句題答完後才顯示
    if _quick_mode and not ((is_reading_mcq or is_reading) and st.session_state.get("show_analysis")):
        nxt_col.empty()
    elif nxt_col.button(nxt_label, type="primary", use_container_width=True):
        if st.session_state.q_idx + 1 < len(st.session_state.quiz_list):
            next_idx = st.session_state.q_idx + 1
            # 競賽模式：答完自動跳下一題（不等 show_analysis）
            if _race_mode:
                st.session_state.q_idx += 1
                _clear_q()
                st.rerun()
            # 預先載入下一題聽力音檔
            next_q = st.session_state.quiz_list[next_idx]
            if next_q.get('_type') == 'listen_phon':
                _nx_num = str(next_q.get('總編號', '')).strip()
                _nx_sym = str(next_q.get('KK符號', '')).strip()
                _nx_qid = next_q.get('題目ID', '')
                try:
                    _nx_key = f"{int(_nx_num):02d}-{_nx_sym}".lower()
                except:
                    _nx_key = f"{_nx_num}-{_nx_sym}".lower()
                _nx_data_key = f"lp_audio_{next_idx}_{_nx_qid}"
                if not st.session_state.get(_nx_data_key):
                    try:
                        import requests as _req_nx, base64 as _b64_nx
                        _nx_idx = load_audio_file_index()
                        _nx_fid = _nx_idx.get(_nx_key, "")
                        if _nx_fid:
                            _nx_r = _req_nx.get(get_audio_url(_nx_fid), timeout=8)
                            if _nx_r.status_code == 200:
                                st.session_state[_nx_data_key] = _b64_nx.b64encode(_nx_r.content).decode()
                    except:
                        pass
            st.session_state.q_idx += 1
            _clear_q()
            st.rerun()
        else:
            # 競賽模式：顯示成績和排名
            if _race_mode:
                _race_elapsed = time.time() - (st.session_state.get('race_start_time') or time.time())
                _race_min = int(_race_elapsed // 60)
                _race_sec = int(_race_elapsed % 60)
                # V2.9.611：只讀這場競賽題目的紀錄（原本每位學生結束都下載全班全部紀錄）
                _race_logs = _load_logs_for_qids(",".join(sorted(set(
                    str(q.get('題目ID', '')).strip() for q in st.session_state.get('quiz_list', []) if str(q.get('題目ID', '')).strip()))))
                if _race_logs is None:
                    _race_logs = _get_df_l()
                _task_name = st.session_state.get('current_task_name', '')
                _user      = st.session_state.user_name
                _quiz_ids  = set(q.get('題目ID','') for q in st.session_state.get('quiz_list', []))

                # 本次作答統計（用 race_start_time 篩選本次）
                _race_start = st.session_state.get('race_start_time') or 0
                _my_logs_all = _race_logs[
                    (_race_logs['姓名'] == _user) &
                    (_race_logs['題目ID'].isin(_quiz_ids))
                ] if not _race_logs.empty else pd.DataFrame()
                # 本次：只算 race_start_time 之後的記錄
                if not _my_logs_all.empty and '時間' in _my_logs_all.columns and _race_start:
                    try:
                        import datetime as _dt
                        _race_start_dt = _dt.datetime.fromtimestamp(_race_start)
                        _my_logs = _my_logs_all[pd.to_datetime(_my_logs_all['時間']) >= _race_start_dt]
                    except:
                        _my_logs = _my_logs_all
                else:
                    _my_logs = _my_logs_all

                _total    = len(_quiz_ids)
                _answered = len(set(_my_logs['題目ID'].tolist())) if not _my_logs.empty else 0
                _correct  = len(_my_logs[_my_logs['結果'].fillna('').str.contains('✅', na=False)]) if not _my_logs.empty else 0
                _wrong    = _answered - _correct
                _acc      = f"{int(_correct/_answered*100)}%" if _answered else "0%"
                _race_no  = st.session_state.get('race_attempt', 1)

                st.markdown(f"## 🏆 競賽完成！（第 {_race_no} 次）")
                rc1, rc2, rc3, rc4 = st.columns(4)
                rc1.metric("⏱ 作答時間", f"{_race_min}分{_race_sec:02d}秒")
                rc2.metric("📝 題數", f"{_answered}/{_total}")
                rc3.metric("✅ 答對", _correct)
                rc4.metric("🎯 正確率", _acc)

                # 排名計算（每人每次分開，以 race_no 區分）
                if not _race_logs.empty:
                    _all_stus_logs = _race_logs[_race_logs['題目ID'].isin(_quiz_ids)].copy()
                    # 每人按時間分組成多次參賽（每次間隔超過5分鐘算新一次）
                    _rank_data = []
                    for _stu, _sg in _all_stus_logs.groupby('姓名'):
                        if '時間' not in _sg.columns: continue
                        _sg = _sg.sort_values('時間')
                        try:
                            _times = pd.to_datetime(_sg['時間'])
                            _gaps  = _times.diff().dt.total_seconds().fillna(9999)
                            _attempt_no = (_gaps > 300).cumsum() + 1
                            _sg = _sg.copy()
                            _sg['參賽次'] = _attempt_no
                        except:
                            _sg['參賽次'] = 1

                        for _ano, _ag in _sg.groupby('參賽次'):
                            _s_correct = len(_ag[_ag['結果'].fillna('').str.contains('✅', na=False)])
                            _s_ans     = len(set(_ag['題目ID'].tolist()))
                            _s_acc     = _s_correct / _total if _total else 0
                            try:
                                _t_sorted = pd.to_datetime(_ag['時間']).sort_values()
                                _s_time   = (_t_sorted.iloc[-1] - _t_sorted.iloc[0]).total_seconds() if len(_t_sorted) > 1 else 9999
                            except:
                                _s_time = 9999
                            _rank_data.append({
                                '姓名': _stu,
                                '次數': int(_ano),
                                '答題數': _s_ans,
                                '答對數': _s_correct,
                                '正確率_num': _s_acc,
                                '作答秒數': _s_time,
                            })

                    if _rank_data:
                        _rank_df = pd.DataFrame(_rank_data).sort_values(
                            ['正確率_num', '作答秒數'], ascending=[False, True]
                        ).reset_index(drop=True)
                        _rank_df.index += 1
                        _rank_df['正確率'] = _rank_df['正確率_num'].apply(lambda x: f"{int(x*100)}%")
                        _rank_df['作答時間'] = _rank_df['作答秒數'].apply(
                            lambda x: f"{int(x//60)}分{int(x%60):02d}秒" if x < 9000 else "—"
                        )
                        _rank_df = _rank_df[['姓名','次數','答題數','答對數','正確率','作答時間']]

                        _my_rows = _rank_df[_rank_df['姓名'] == _user]
                        if not _my_rows.empty:
                            st.success(f"🥇 本次正確率排名：第 **{_my_rows.index[0]}** 名 / 共 {len(_rank_df)} 筆")

                        st.markdown("**📊 班級排名（含多次參賽）**")
                        st.dataframe(_rank_df, use_container_width=True, hide_index=False)

                # 按鈕
                _btn1, _btn2 = st.columns(2)
                if _btn1.button("🔁 再次參賽", type="primary", use_container_width=True):
                    st.session_state.update({
                        "quiz_loaded": False, "range_confirmed": False,
                        "race_mode": True,
                        "race_attempt": st.session_state.get('race_attempt', 1) + 1,
                        "race_start_time": None,
                        "show_analysis": False, "current_res": "",
                        "ans": [], "used_history": [], "shuf": [],
                    })
                    st.rerun()
                if _btn2.button("🏁 返回主選單", use_container_width=True):
                    st.session_state.update({
                        "quiz_loaded": False, "range_confirmed": False,
                        "race_mode": False, "race_attempt": 1,
                    })
                    st.rerun()
            else:
                st.session_state.update({"quiz_loaded": False, "range_confirmed": False})
                st.rerun()

    if st.button("🏁 🔴 結束作答 (返回主選單)", use_container_width=True):
        st.session_state.update({"quiz_loaded": False, "range_confirmed": False})
        st.rerun()

    show_version_caption()
