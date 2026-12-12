"""Build an article directory at its year tag or a companion Markdown file on main."""
from pathlib import Path
import subprocess
import sys
import tempfile

target = Path(sys.argv[1]).resolve()
if target.is_dir():
    source, tag = target/"paper.md", "y" + target.name[:4]
else:
    source, tag = target, "main"
folder = source.parent
title = source.read_text().splitlines()[0].removeprefix("# ")
url = "https://github.com/arivero/qcdstring/blob/" + tag + "/"
with tempfile.TemporaryDirectory() as work:
    lua = Path(work)/"links.lua"
    lua.write_text('local base = "'+url+'"\nlocal here = "'+folder.relative_to(Path(__file__).resolve().parents[1]).as_posix()+'/";\n'+"""
function Link(link)
  local path = link.target
  if not path:match("^%a[%w+.-]*:") and path:sub(1,1) ~= "#" then
    local parent = here
    while path:sub(1,3) == "../" do
      path = path:sub(4)
      parent = parent:gsub("[^/]+/$","")
    end
    link.target = base .. parent .. path
  end
  return link
end
""")
    subprocess.run(["pandoc",source.name,"--from=markdown+tex_math_dollars",
        "--standalone","--lua-filter="+str(lua),"-V","papersize=a4",
        "-V","geometry:margin=23mm","-V","fontsize=11pt",
        "-V","colorlinks=true","-V","urlcolor=teal","-V","linkcolor=teal",
        "-V","header-includes=\\setlength{\\emergencystretch}{3em}",
        "-M","title-meta="+title,"-o",str(Path(work)/"paper.tex")],
        cwd=folder, check=True)
    for _ in range(2):
        result = subprocess.run(["xelatex","-halt-on-error","-interaction=nonstopmode",
              "-output-directory="+work,str(Path(work)/"paper.tex")],
              cwd=folder, capture_output=True,text=True)
        if result.returncode:
            print(result.stdout[-2000:])
            result.check_returncode()
    output=(Path(work)/'paper.log').read_text(errors='replace').splitlines()
    for i, line in enumerate(output):
        if 'Overfull' in line or 'Missing character' in line:
            print(*output[i:i+3])
    source.with_suffix(".pdf").write_bytes((Path(work)/"paper.pdf").read_bytes())
