import os
import streamlit as st
from dotenv import load_dotenv
from helius_ewdaddy_client import get_assets_by_owner, get_token_accounts_by_owner, get_asset

load_dotenv()
api_key = os.getenv("HELIUS_API_KEY")

st.set_page_config(page_title="Solana Wallet X-Ray", layout="wide")

st.title("Solana Wallet X-Ray (Helius)")

if not api_key:
    st.error("Set HELIUS_API_KEY in your .env file before using the app.")
    st.stop()

addr = st.text_input("Wallet address", placeholder="Enter Solana wallet address...")
view = st.radio("View", ["Overview", "Fungible tokens", "Single asset"])

if st.button("Run") and addr:
    if view == "Overview":
        with st.spinner("Loading assets..."):
            assets = get_assets_by_owner(addr)
        st.subheader(f"Total assets: {len(assets)}")
        for a in assets:
            meta = a.get("content", {}).get("metadata", {})
            name = meta.get("name") or a.get("id")
            interface = a.get("interface")
            st.write(f"- **{name}** · `{interface}`")

    elif view == "Fungible tokens":
        with st.spinner("Loading fungible tokens..."):
            tokens = get_token_accounts_by_owner(addr)
        rows = []
        for t in tokens:
            meta = t.get("content", {}).get("metadata", {})
            name = meta.get("name")
            symbol = meta.get("symbol")
            mint = t.get("id")
            rows.append({"name": name, "symbol": symbol, "mint": mint})
        st.dataframe(rows)

    elif view == "Single asset":
        mint = st.text_input("Mint address", key="mint")
        if mint and st.button("Lookup asset", key="lookup"):
            with st.spinner("Loading asset..."):
                asset = get_asset(mint)
            st.json(asset)
