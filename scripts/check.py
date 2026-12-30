"""Read-only local CAD capability and project inventory. Does not start any app."""
import json,sys,os,importlib.util
from pathlib import Path
h=Path.home()
skills=Path(__file__).resolve().parents[2]
def registered(name):
 try:
  import winreg
  with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT,name+'\\CLSID') as k:return bool(winreg.QueryValue(k,None))
 except (ImportError,OSError):return False
items=['solidworks-automation','solidworks-automation/subskills/solidworks-engineering-drawing','solidworks-automation/subskills/autocad-automation','nx-stamping-die','nx-modeling','nx-gui-session','nx-journal','stamping-die-drawing','dfm','tool-die-maker']
out={'skills':{i:(skills/i/'SKILL.md').is_file() for i in items},'libraries':{k:importlib.util.find_spec(k) is not None for k in ('cadquery','ezdxf','win32com')},'registered':{k:registered(k) for k in ('SldWorks.Application','AutoCAD.Application','AutoCAD.Application.24.3')},'nx_batch':(Path(os.environ.get('UGII_BASE_DIR',r'C:\Program Files\Siemens\NX2506'))/'NXBIN/run_journal.exe').is_file()}
if len(sys.argv)>1:
 p=Path(sys.argv[1]).resolve(strict=True)
 if not p.is_dir():raise ValueError("Project directory required")
 from collections import Counter
 out['files']=dict(Counter(f.suffix.lower() for f in p.rglob('*') if f.is_file() and f.suffix.lower() in {'.sldasm','.sldprt','.slddrw','.prt','.step','.stp','.dwg','.dxf','.pdf'}))
print(json.dumps(out,indent=2))
