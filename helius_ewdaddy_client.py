import os
import requests
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv

load_dotenv()

HELIUS_API_KEY = os.getenv("HELIUS_API_KEY")
HELIUS_BASE_URL = os.getenv("HELIUS_RPC_URL", "https://mainnet.helius-rpc.com")

if not HELIUS_API_KEY:
    raise RuntimeError("Set HELIUS_API_KEY in your environment")

def _post(method: str, params: Dict[str, Any]) -> Any:
    payload = {
        "jsonrpc": "2.0",
        "id": "asset-scout",
        "method": method,
        "params": params,
    }
    resp = requests.post(
        HELIUS_BASE_URL,
        json=payload,
        timeout=10,
        headers={"Content-Type": "application/json", "apikey": HELIUS_API_KEY},
    )
    resp.raise_for_status()
    data = resp.json()
    if "error" in data:
        raise RuntimeError(data["error"])
    return data["result"]

def get_assets_by_owner(owner: str, page: int = 1, limit: int = 100) -> List[Dict[str, Any]]:
    result = _post(
        "getAssetsByOwner",
        {"ownerAddress": owner, "page": page, "limit": limit, "displayOptions": {"showFungible": True}},
    )
    return result.get("items", [])

def get_token_accounts_by_owner(owner: str) -> List[Dict[str, Any]]:
    items = get_assets_by_owner(owner)
    return [it for it in items if it.get("interface") == "fungibleToken"]

def get_asset(mint: str) -> Optional[Dict[str, Any]]:
    return _post("getAsset", {"id": mint})
