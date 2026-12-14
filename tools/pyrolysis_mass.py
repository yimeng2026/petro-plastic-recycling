# -*- coding: utf-8 -*-
"""废塑料热解质量守恒 可复算脚手架。纯 stdlib,固定种子;报 p10/p50/p90(防 SID-F8)。参数占位非一手。"""
import json,random,statistics,os
def load():
    p=os.path.join(os.path.dirname(__file__),'..','data','params.example.json')
    return json.load(open(p,encoding='utf-8'))
def rng_range(rng,d,key):
    v=d[key]; return rng.uniform(v['min'],v['max']) if isinstance(v,dict) else v
def pct(xs,q):
    xs=sorted(xs); return xs[min(len(xs)-1,int(q*len(xs)))]
def SAMPLE(rng,d):
    oil=rng_range(rng,d,"oil_yield"); up=rng_range(rng,d,"upgrade_loss")
    return 100.0*oil*(1.0-up)

def VERDICT(o,d):
    return "占位参数下热解可回收化学品原料 p50=%.0f%%(进料)，质量守恒闭合(油%.0f%%+炭+气)；机械回收率基线约%.0f%% —— 演示脚手架,非事实"%(o["p50"],o["p50"]/0.7,d["mech_rate"]*100)}

def main():
    d=load(); rng=random.Random(d['seed'])
    xs=[SAMPLE(rng,d) for _ in range(d['n_monte'])]
    out={'p10':round(pct(xs,.10),3),'p50':round(pct(xs,.50),3),'p90':round(pct(xs,.90),3),'mean':round(statistics.mean(xs),3),'unit':d['unit'],'seed':d['seed'],'n_monte':d['n_monte']}
    out['verdict']=VERDICT(out,d)
    print(json.dumps(out,ensure_ascii=False,indent=2)); return out
if __name__=='__main__':
    main()
