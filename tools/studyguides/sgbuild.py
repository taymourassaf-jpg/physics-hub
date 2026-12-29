import json,sys,importlib.util
sys.path.insert(0,'/home/user/decks')
import sg1,sg2,sg3,sg4
spec=importlib.util.spec_from_file_location('extra','/home/user/physics-hub/tools/decks/extra.py');ex=importlib.util.module_from_spec(spec);spec.loader.exec_module(ex)
G={**sg1.G,**sg2.G,**sg3.G};out={}
for k,g in G.items():
    x=ex.X[k];out[k]={**g,'real':sg4.REAL[k],'goals':x['goals'],'ex':x['ex'],'mistakes':x['mistakes'],'chk':x['chk']}
json.dump(out,open('/home/user/physics-hub/studyguides.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out))
