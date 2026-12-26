from pathlib import Path
import sys,json
from authoring import load_edit_session
def main(manifest_path,output_path):
 s=load_edit_session(manifest_path)
 clips=sorted(s.items(kind='VIDEO'),key=lambda x:x['start_ms'])
 assert len(clips)==48 and len(s.items(kind='TEXT'))==84 and len(s.items(kind='AUDIO'))==99
 # Limited movement. Hold the frame near the faces, birds, rooster and gap between poles.
 moves={1:(1.02,1.066,0,0,.003,.008),2:(1.052,1.016,0,0,0,0),4:(1.034,1.012,0,0,0,0),5:(1.072,1.05,.04,-.032,0,0),6:(1.02,1.06,0,-.02,0,.008),7:(1.055,1.012,-.012,0,.024,0),8:(1.012,1.055,0,-.012,0,0),10:(1.065,1.062,.036,-.035,0,0),11:(1.012,1.058,0,.026,0,0),12:(1.052,1.018,-.02,0,0,0),13:(1.062,1.035,.034,-.015,0,0),14:(1.025,1.062,0,-.028,0,0),16:(1.03,1.006,0,0,-.025,-.004),18:(1.045,1.058,.025,-.032,0,.008),20:(1.082,1.015,.038,0,.03,0),21:(1.049,1.012,.017,0,.006,0),22:(1.015,1.065,0,.012,0,0),23:(1.058,1.017,-.012,0,0,0),25:(1.018,1.043,0,0,0,.012),26:(1.022,1.006,0,0,0,0),28:(1.018,1.063,0,0,0,.004),31:(1.058,1.01,0,0,0,0),32:(1.058,1.048,.029,-.03,0,0),33:(1.02,1.052,0,.012,0,.012),34:(1.016,1.052,0,-.018,0,0),35:(1.016,1.07,0,-.018,0,-.01),37:(1.018,1.06,0,-.012,0,0),39:(1.052,1.046,.032,-.028,0,.012),40:(1.016,1.074,0,-.021,0,-.018),42:(1.04,1.016,0,0,-.018,0),43:(1.056,1.016,-.015,0,0,0),44:(1.06,1.054,.03,-.034,0,0),45:(1.006,1.021,0,0,-.004,-.017),47:(1.018,1.046,0,.014,0,0),48:(1.06,1.012,-.038,0,0,0)}
 with s.batch():
  for i in (11,21,25,26):
   c=clips[i-1];s.replace_clip(c['id'],f'r{i}',duration_ms=c['duration_ms'],timing='slot')
  for i,(a,b,x,y,j,k) in moves.items():
   c=clips[i-1]
   for prop,mi,ma in [('scale_x',a,b),('scale_y',a,b),('position_x',x,y),('position_y',j,k)]:
    s.set_keyframes(c['id'],prop,[dict(time_ms=0,value=mi),dict(time_ms=c['duration_ms'],value=ma)])
 s.save(output_path)
if __name__=='__main__':main(*sys.argv[1:])