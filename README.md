# Majsoul Daily Login

通过 GitHub Actions 每日定时登录雀魂。

## 使用方法

1. Fork 本仓库。
2. 进入 **Settings → Secrets and variables → Actions → New repository secret**，依次添加：
   - `MAJSOUL_EMAIL`：雀魂登录邮箱。
   - `MAJSOUL_PASSWD`：雀魂登录密码。
3. 进入仓库的 **Actions** 页面，选择 **Majsoul-Login** workflow，并启用定时任务。

   ![enable-GitHub-Actions-workflow](https://user-images.githubusercontent.com/90035785/224888848-be15ba52-1892-4a2b-9cef-b321b9a25165.jpg)

配置完成后，任务会在每天 UTC+8 05:00 自动运行，也可以通过 **Run workflow** 手动执行。

运行结束后，可在对应任务的 **Artifacts** 中下载登录过程截图。

## 致谢

参考 [liqwang/majsoul-login](https://github.com/liqwang/majsoul-login) 实现。
