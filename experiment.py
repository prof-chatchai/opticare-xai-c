import itertools,json,math
from fractions import Fraction as F
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import numpy as np
# B: finite choice mechanisms; same observed choice, different counterfactual
T=[F(i,100) for i in range(101)]; S=[t for t in T if t>=F(1,2)]
assert min(4*t-3 for t in S)==-1 and max(4*t-3 for t in S)==1
# C: enumerate fair pairwise independent distributions uniform on four distinct binary outcomes
bits=list(itertools.product(range(2),repeat=3)); vals=[]
for rows in itertools.combinations(bits,4):
 if all(sum(r[i] for r in rows)==2 for i in range(3)) and all(sum(r[i]*r[j] for r in rows)==1 for i,j in itertools.combinations(range(3),2)):
  vals.append(F(sum(all(r) for r in rows),4))
assert min(vals)==0 and max(vals)==F(1,4)
# real public dataset: descriptive domain partition, not clinical validation
X,y=load_breast_cancer(return_X_y=True); tr,te=train_test_split(np.arange(len(y)),test_size=.4,random_state=38,stratify=y)
m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=3000)).fit(X[tr],y[tr]); p=m.predict_proba(X[te])[:,1]; cut=np.median(X[tr,0]); out={}
for name,mask in [('low_radius',X[te,0]<=cut),('high_radius',X[te,0]>cut)]:
 out[name]={'n':int(mask.sum()),'positive_fraction':float(y[te][mask].mean()),'accuracy':float(((p[mask]>=.5)==y[te][mask]).mean()),'brier':float(((p[mask]-y[te][mask])**2).mean())}
res={'B_grid_points':len(S),'B_target_range':[-1,1],'C_pairwise_independent_distributions':len(vals),'C_triple_range':[float(min(vals)),float(max(vals))],'C_public_dataset':out,'limitations':'constructed feature partition, class mix confounding, no transport guarantee; B synthetic mathematical control only'}
print(json.dumps(res,indent=2));open('results.json','w').write(json.dumps(res,indent=2))
