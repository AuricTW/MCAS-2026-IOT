作業放在 Lab10 Homework 資料夾
檔名格式：Lab10_學號.檔名（例如 Lab10_N96141234_10-1.png）

10-1（30%）執行 agent.py，截圖三段對話（畫面需包含 🔧 工具呼叫）
          (1) 直接控制：例如「把燈打開」
          (2) 先查資料再判斷：例如「台南超過 25 度就嗶兩聲」
          (3) 條件不成立：例如「CPU 超過 80 度就開燈」，預期結果為不開燈
10-2（40%）新增一個工具並加入 TOOLS，截圖 Agent 呼叫新工具的畫面，並上傳 agent.py
          例如：blink_led（閃燈）、set_brightness（PWM 調亮度）、play_melody（蜂鳴器播放旋律）
          建議接上 LED 和蜂鳴器測試；未接線可用模擬模式
10-3（30%）報告 report.pdf
          (a) 設計 3 個問題，記錄 Agent 呼叫的工具
          (b) 至少一次 Agent 判斷錯誤的情況、修改方式（docstring 或 SYSTEM_INSTRUCTION）與修改後的結果
              可使用投影片的實驗：從 TOOLS 移除 get_weather，輸入「台南超過 25 度就嗶兩聲」
              修改前、後各測試數次並記錄結果

注意：.env（含 API Key）不要上傳
