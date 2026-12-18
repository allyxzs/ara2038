
"""Core planner for ARA 2038 Wildfire Detection Drone Planner (stdlib only)."""
DEMO=[{"name": "Ridge sector", "demand": 920, "capacity": 1000, "urgency": 5}, {"name": "Pine valley", "demand": 760, "capacity": 1000, "urgency": 4}, {"name": "River bend", "demand": 430, "capacity": 800, "urgency": 2}, {"name": "North slope", "demand": 980, "capacity": 1000, "urgency": 5}, {"name": "Plantation edge", "demand": 610, "capacity": 750, "urgency": 3}, {"name": "Village buffer", "demand": 350, "capacity": 500, "urgency": 4}]
PALETTE="#e879f9"
def _r2(x): return round(x+1e-9,2)
def plan(items):
    if not isinstance(items,list) or not items: raise ValueError("items must be a non-empty array")
    out=[]
    for it in items:
        if not isinstance(it,dict) or not str(it.get("name","")).strip(): raise ValueError("each item needs a name")
        demand,capacity,urgency=float(it["demand"]),float(it["capacity"]),float(it["urgency"])
        if capacity<=0: raise ValueError("capacity must be > 0: "+str(it["name"]))
        if demand<0: raise ValueError("demand must be >= 0: "+str(it["name"]))
        if not 1<=urgency<=5: raise ValueError("urgency must be 1-5: "+str(it["name"]))
        u=_r2(demand/capacity*100)
        status="critical" if u>=95 or (urgency>=5 and u>=85) else ("watch" if u>=75 else "ok")
        out.append({"name":it["name"],"demand":it["demand"],"capacity":it["capacity"],"urgency":it["urgency"],
          "utilization":u,"headroom":_r2(capacity-demand),"score":_r2(urgency*min(u,150)/10),"status":status})
    out.sort(key=lambda x:-x["score"])
    td=_r2(sum(float(i["demand"]) for i in items)); tc=_r2(sum(float(i["capacity"]) for i in items))
    alerts=sum(1 for i in out if i["status"]!="ok")
    rec="expand" if any(i["status"]=="critical" for i in out) else ("rebalance" if alerts else "monitor")
    return {"items":out,"total_demand":td,"total_capacity":tc,"utilization":_r2(td/tc*100),
             "alerts":alerts,"top_priority":out[0]["name"],"recommendation":rec}
def grafico():
    bars=""
    for i,it in enumerate(DEMO):
        u=_r2(it["demand"]/it["capacity"]*100); w=min(u,120)/120*560
        bars+=f'<text x="20" y="{70+i*52}" font-family="sans-serif" font-size="17" fill="#eef2ff">{it["name"]}</text><rect x="230" y="{52+i*52}" width="560" height="24" rx="12" fill="#ffffff22"/><rect x="230" y="{52+i*52}" width="{w:.2f}" height="24" rx="12" fill="#e879f9"/><text x="800" y="{70+i*52}" font-family="sans-serif" font-size="17" fill="#eef2ff">{u:.2f}%</text>\n'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400"><rect width="900" height="400" rx="24" fill="#070b14"/><text x="20" y="36" font-family="sans-serif" font-size="24" fill="#ffffff">ARA 2038 — Wildfire Detection Drone Planner utilization</text>\n{bars}</svg>\n'
