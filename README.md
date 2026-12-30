# signup-practice

社團報名頁的名額，從 30 人改成 40 人。這是[〈版本控制與自動測試：GitHub 實作〉](https://swanky.github.io/education/software-engineering/learn/first-pull-request/)的示範，照八個步驟做過一遍，留下來的紀錄都在這裡。

| 想看什麼 | 打開哪裡 |
|---|---|
| 先紅叉、再綠勾，然後合併 | [第一張 PR](https://github.com/swanky/signup-practice/pull/1/commits) |
| 故意多打一個等號，被考題抓到 | [第二張 PR](https://github.com/swanky/signup-practice/pull/2/commits)，關掉了，沒有合併 |
| AI 寫的考題印出「未通過」，卻是綠勾 | [第三張 PR](https://github.com/swanky/signup-practice/pull/3)，只給人看，沒有合併 |
| 每一次自動考題的結果 | [Actions](https://github.com/swanky/signup-practice/actions)，要登入 GitHub 才看得到印出來的字 |

三個檔各管一件事：`signup.py` 是報名的規則，`test_signup.py` 是考題，`.github/workflows/test.yml` 叫 GitHub 在每次修改之後重考一遍。

紅叉和綠勾的記號，GitHub 只保留 90 天（到 2027 年 3 月底）。過了以後這裡看不到，要看[那一頁](https://swanky.github.io/education/software-engineering/learn/first-pull-request/)的截圖。
