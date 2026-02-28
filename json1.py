import json

with open("sample-data.json", "r") as f:
    data = json.load(f)

interfaces = data["imdata"]

print("Interface Status")
print("=" * 80)
print(f"{'DN':<50} {'Description':<22} {'Speed':<8} {'MTU'}")
print(f"{'-'*50} {'-'*20}  {'-'*6}  {'-'*6}")

for item in interfaces[:3]:
    attr = item["l1PhysIf"]["attributes"]
    dn    = attr.get("dn", "")
    descr = attr.get("descr", "")
    speed = attr.get("speed", "")
    mtu   = attr.get("mtu", "")
    print(f"{dn:<50} {descr:<22} {speed:<8} {mtu}")
