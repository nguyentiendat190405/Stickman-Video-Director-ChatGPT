import numpy as np,json,soundfile as sf
C=json.load(open('cues.json'))
for i,c in enumerate(C):
 y=sf.read('voice/%02d.wav'%i)[0]
 c['amp']=[round(float(np.mean(abs(y[j:j+1600]))),3) for j in range(0,len(y),1600)]
json.dump(C,open('cues.json','w'),ensure_ascii=False)
