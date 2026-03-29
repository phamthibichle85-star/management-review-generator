import streamlit as st

# ========== 你的原始计算函数（一字不改） ==========
def calc_straight_line(asset, years, rate, discount):
    """直线法税盾现值"""
    dep_per_year = asset / years
    tax_shield_per_year = dep_per_year * rate
    pv_total = 0
    for t in range(1, years + 1):
        pv = tax_shield_per_year / ((1 + discount) ** t)
        pv_total += pv
    return pv_total

def calc_ddb(asset, years, rate, discount):
    """双倍余额递减法税盾现值"""
    dep_list = []
    remaining = asset
    remaining_years = years
    rate_ddb = 2 / years


    for t in range(1, years + 1):
        if remaining_years <= 2:
            dep = remaining / remaining_years
        else:
            dep = remaining * rate_ddb
            if dep > remaining:
                dep = remaining
        dep_list.append(dep)
        remaining -= dep
        remaining_years -= 1

    pv_total = 0
    for t in range(1, years + 1):
        tax_shield = dep_list[t-1] * rate
        pv = tax_shield / ((1 + discount) ** t)
        pv_total += pv
    return pv_total

# ========== Streamlit 界面 ==========
st.set_page_config(page_title="折旧税盾模拟器", layout="centered")
st.title("📊 折旧税盾模拟器")
st.markdown("对比直线法与双倍余额递减法（DDB）下的税盾现值，辅助企业设备投资决策。")

# 侧边栏输入参数
st.sidebar.header("参数输入")
asset = st.sidebar.number_input("资产原值 (元)", value=1_000_000, step=100_000)
years = st.sidebar.slider("使用年限 (年)", 1, 20, 10)
rate = st.sidebar.number_input("企业所得税率", value=0.25, step=0.01, format="%.2f")
discount = st.sidebar.number_input("折现率", value=0.05, step=0.01, format="%.2f")

if st.button("开始计算", type="primary"):
    # 调用你的计算函数
    result_sln = calc_straight_line(asset, years, rate, discount)
    result_ddb = calc_ddb(asset, years, rate, discount)
    diff = result_ddb - result_sln

    # 展示结果
    st.success("测算完成")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("直线法税盾现值", f"{result_sln:,.2f} 元")
    with col2:
        st.metric("双倍余额递减法税盾现值", f"{result_ddb:,.2f} 元")
    st.metric("差额（DDB - 直线法）", f"{diff:,.2f} 元", 
              delta="DDB更优" if diff > 0 else "直线法更优", 
              delta_color="normal")
    
    st.info("💡 **商业解读**：税盾现值越高，代表该折旧政策能在早期为企业保留更多现金流。")
else:
    st.info("👈 在左侧输入参数，点击「开始计算」")

# 可选：添加一个简单的水印或说明
st.caption("基于会计学折旧原理与财务净现值模型")