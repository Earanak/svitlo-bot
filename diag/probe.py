import subprocess
u="https://www.dtek-oem.com.ua/ua/shutdowns"
print("HEAD",subprocess.run(["curl","-s","-m","15","-D","-",u],capture_output=True,text=True).stdout[:1500])
o=subprocess.run(["curl","-s","-L","-m","25","--max-redirs","6","-c","/tmp/cj","-b","/tmp/cj","-w","\nFINAL %{http_code} %{num_redirects} %{url_effective}",u],capture_output=True,text=True).stdout
print("FOLLOW",len(o),"edet15" if "edet=15" in o else "","csrf" if "csrf-token" in o else "",o[:300],o.splitlines()[-1])
