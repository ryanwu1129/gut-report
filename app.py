import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime  # 引入日期時間模組

st.set_page_config(page_title="腸道菌相分析報告")

uploaded_file = st.file_uploader("請上傳 CSV", type="csv")

if uploaded_file:
    try:
        all_data = pd.read_csv(uploaded_file, header=None)
        df = all_data.iloc[:, [6, 7]].dropna()
        df.columns = ['Name', 'Value']
        df['Value'] = pd.to_numeric(df['Value'], errors='coerce')
        df = df.dropna().reset_index(drop=True)

        if len(df) >= 5:
            # 1. 數據準備 (統一顏色版)
            gv = df.iloc[:3]['Value'].tolist()
            bv = df.iloc[3:5]['Value'].tolist()
            tg, tb = sum(gv), sum(bv)

            main_green = '#79C99E'
            main_pink = '#EBB2A8'
            c_out = [main_green]*3 + [main_pink]*2
            c_in = [main_green, main_pink]

            fig, ax = plt.subplots(figsize=(10, 10))
            
            # 2. 繪圖 (左綠右粉，真實比例)
            ax.pie(gv + bv, radius=1.0, colors=c_out, startangle=90, 
                   counterclock=True, wedgeprops=dict(width=0.08, edgecolor='w'))
            ax.pie([tg, tb], radius=0.92, colors=c_in, startangle=90, 
                   counterclock=True, wedgeprops=dict(width=0.45, edgecolor='w'))

            ax.set(aspect="equal")
            plt.axis('off')
            st.pyplot(fig)
            
            # --- 3. 生成帶有日期時間的檔名 ---
            now = datetime.now().strftime("%Y%m%d_%H%M%S") # 格式如：20260105_123045
            file_name = f"report_{now}.png"
            
            # 儲存暫存檔
            plt.savefig("temp.png", transparent=True, dpi=300, bbox_inches='tight', pad_inches=0)
            
            # 下載按鈕
            with open("temp.png", "rb") as f:
                st.download_button(
                    label=f"📥 下載報告 ({file_name})",
                    data=f,
                    file_name=file_name,
                    mime="image/png"
                )
            
        else:
            st.error("數據列數不足")
    except Exception as e:
        st.error(f"發生錯誤：{e}")