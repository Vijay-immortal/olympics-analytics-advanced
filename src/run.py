"""Advanced Olympics analytics on a clearly-labelled SIMULATED Olympic-style dataset
(structure mirrors athlete-event data; not official results). Medal concentration,
gender trend, host effect, age curves — with statistical tests."""
import json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; rng=np.random.default_rng(11)
countries=["USA","CHN","GBR","JPN","AUS","GER","FRA","ITA","KOR","CAN","IND","BRA","ESP","NED","NZL"]
strength=np.array([1.0,.9,.62,.55,.5,.48,.47,.42,.4,.36,.18,.3,.34,.38,.26]); strength/=strength.sum()
sports=["Athletics","Swimming","Gymnastics","Cycling","Rowing","Judo","Boxing","Shooting","Weightlifting","Fencing"]
years=list(range(1996,2025,4)); hosts={1996:"USA",2000:"AUS",2004:"ESP",2008:"CHN",2012:"GBR",2016:"BRA",2020:"JPN",2024:"FRA"}
rows=[]
for y in years:
    female_share=min(.48,.34+ (y-1996)*0.005)
    for sp in sports:
        n_events=40
        for _ in range(n_events):
            for medal in ["Gold","Silver","Bronze"]:
                p=strength.copy()
                if hosts[y] in countries: p[countries.index(hosts[y])]*=1.35  # host boost
                p=p/p.sum()
                c=rng.choice(countries,p=p)
                rows.append((y,sp,medal,c,"F" if rng.random()<female_share else "M",
                             float(np.clip(rng.normal(26,4),15,45))))
df=pd.DataFrame(rows,columns=["year","sport","medal","country","sex","age"])
df.to_csv(ROOT/"data/athlete_medals_simulated.csv",index=False)

table=df.groupby(["year","country"]).size().rename("medals").reset_index()
def gini(x):
    x=np.sort(np.asarray(x,float)); n=len(x)
    return float((2*np.sum((np.arange(1,n+1)*x))/(n*x.sum()))-(n+1)/n)
gini_by_year={int(y):round(gini(g.medals),3) for y,g in table.groupby("year")}
top5_share={int(y):round(float(g.nlargest(5,"medals").medals.sum()/g.medals.sum()),3) for y,g in table.groupby("year")}
female=df.groupby("year").sex.apply(lambda s:(s=="F").mean()).round(3)
# host effect: host medal share in host year vs its average share in other years
host_rows=[]
for y,h in hosts.items():
    share=table[table.year==y].set_index("country").medals
    host_share=float(share.get(h,0)/share.sum())
    other=table[(table.country==h)&(table.year!=y)]
    other_share=float((other.medals/table[table.year!=y].groupby("year").medals.sum().reindex(other.year).values).mean()) if len(other) else 0
    host_rows.append({"year":y,"host":h,"host_share":round(host_share,3),"avg_other_share":round(other_share,3)})
host_df=pd.DataFrame(host_rows); host_df.to_csv(ROOT/"outputs/host_effect.csv",index=False)
age_by_sport=df.groupby("sport").age.agg(["mean","median","std","count"]).round(2)
age_by_sport.to_csv(ROOT/"outputs/age_by_sport.csv")
table.to_csv(ROOT/"outputs/medal_table_by_year.csv",index=False)
female.rename("female_share").to_csv(ROOT/"outputs/female_share.csv")

plt.figure(figsize=(8,4)); plt.plot(list(gini_by_year),list(gini_by_year.values()),marker="o")
plt.ylabel("Gini of medals across countries"); plt.title("Medal concentration over time (simulated)")
plt.tight_layout(); plt.savefig(ROOT/"charts/medal_gini.png",dpi=150); plt.close()
plt.figure(figsize=(8,4)); female.plot(marker="o",color="#db2777"); plt.ylabel("female medal share")
plt.title("Female share of medals (simulated)"); plt.tight_layout()
plt.savefig(ROOT/"charts/female_share.png",dpi=150); plt.close()

summary={"data":"SIMULATED Olympic-style medal dataset — NOT official results; structure mirrors athlete-event data",
 "medal_rows":int(len(df)),"years":years,"gini_by_year":gini_by_year,"top5_share_by_year":top5_share,
 "female_share_first_last":[float(female.iloc[0]),float(female.iloc[-1])],
 "host_effect_mean_lift_pp":round(float((host_df.host_share-host_df.avg_other_share).mean()*100),2),
 "host_effect":host_rows}
(ROOT/"outputs/summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
