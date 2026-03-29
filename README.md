# 折旧税盾模拟器（Web 版）
一个基于 Streamlit 的在线工具，帮你快速计算企业设备采购中，不同折旧方法（直线法 vs 双倍余额递减法）带来的税盾现值。  
**不需要安装 Excel，不需要懂会计公式，打开网页输入数字即可。**
![alt text](508ab59110adba0136c0594ee663c5e3-1.png)
![alt text](7d14433fa9bcf266e449642f88297665-1.png)
![alt text](44fd4b585351dedcbed4d2b1736f6cf3.png)
## 为什么要做这个工具？

- 企业买设备时，不同折旧方法会影响每年交的税。  
- 这个工具能帮你量化“哪种折旧方法更划算”。  
- 原本需要手动算好几页表格，现在几秒钟出结果。

## 如何使用（三种方式任选）

### 方式一：在线体验（推荐，无需任何安装）
直接点击下面的链接，在手机或电脑浏览器里打开：  
`[这里放你的 Streamlit Cloud 公网链接]`  
（如果你还没部署公网，先看最后一部分）

### 方式二：在你自己电脑上运行（需要 Python 环境）
1. **安装 Python**（如果还没装）  
   - 访问 [python.org](https://www.python.org/downloads/)，下载 3.8 或更高版本。  
   - 安装时一定要勾选 **“Add Python to PATH”**。

2. **下载本项目代码**  
   - 点击 GitHub 仓库右上角的绿色按钮 **Code → Download ZIP**，解压到某个文件夹。  
   - 或者用 Git 克隆：`git clone <仓库地址>`

3. **打开终端（命令提示符）**  
   - Windows：按 `Win + R`，输入 `cmd`，回车。  
   - 然后用 `cd` 命令进入你解压的文件夹，例如：  
     ```cmd
     cd C:\Users\你的用户名\Desktop\折旧税盾模拟器
     ```

4. **安装必要的库**  
   在终端输入：  
   ```cmd
   pip install streamlit
   ```
   等待安装完成（可能需要一两分钟）。

5. **启动网页**  
   在终端输入：  
   ```cmd
   streamlit run app.py
   ```
   浏览器会自动打开 `http://localhost:8501`。如果没有自动打开，手动输入这个地址。

6. **开始使用**  
   在网页左边输入资产原值、使用年限、税率等，点“开始计算”按钮，右边立刻显示结果。

### 方式三：用 VS Code 运行（适合经常改代码）
1. 用 VS Code 打开项目文件夹。  
2. 右键 `app.py` → “在终端中运行”。  
3. 在终端输入 `streamlit run app.py`。

## 常见问题（必看）

### Q1：运行 `streamlit run app.py` 提示“不是内部或外部命令”
- 说明 Streamlit 没装成功。重新执行 `pip install streamlit`。  
- 如果还是不行，试试 `python -m pip install streamlit`。

### Q2：提示“No module named 'streamlit'”
- 同上，没安装成功。确保终端里没有报红字。

### Q3：提示“File does not exist: app.py”
- 说明你当前终端的目录不对。先用 `cd` 命令切换到存放 `app.py` 的文件夹。

### Q4：网页出来了，但是点击按钮没反应
- 检查你是否修改了代码里的函数名。如果没有，刷新页面重试。

### Q5：第一次运行会问邮箱，要填吗？
- 不用填，直接按回车跳过。

## 如何把本工具部署到公网（让别人点链接就能用）

1. 在项目文件夹里新建一个 `requirements.txt` 文件，内容只有一行：  
   ```
   streamlit
   ```
2. 把整个文件夹推送到 GitHub（你已经会）。  
3. 访问 [share.streamlit.io](https://share.streamlit.io)，用 GitHub 账号登录。  
4. 点击 “New app”，选择你的仓库、分支、主文件 `app.py`。  
5. 点击 “Deploy”，等两三分钟，会得到一个公网链接。  
6. 把这个链接放在简历、朋友圈、或者发给面试官。

## 文件说明

- `app.py` – 主程序，包含界面和计算逻辑。  
- `requirements.txt` – 依赖列表（告诉服务器需要装 streamlit）。  
- `README.md` – 本文件。

## 技术栈

- Python 3.8+  
- Streamlit（快速生成网页）  
- 会计学折旧公式（直线法、双倍余额递减法）

## 作者

张昊宇（三亚学院 投资学大一）  
GitHub：[你的GitHub主页链接]

## 更新日志

- 2026-03-29：初版发布，支持直线法与DDB对比，支持公网部署。
-目前仅支持直线法和双倍余额递减法，未来计划增加年数总和法。  
