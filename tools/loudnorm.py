# two-pass loudnorm to -14 LUFS / -1.5 dBTP (YouTube); video stream copied
import sys,subprocess,json,re
inp,out=sys.argv[1:3]
r=subprocess.run(['ffmpeg','-hide_banner','-i',inp,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex('{'):r.rindex('}')+1])
af=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000"
subprocess.run(['ffmpeg','-v','error','-y','-i',inp,'-af',af,'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print('loudnorm',m['input_i'],'->',-14)
