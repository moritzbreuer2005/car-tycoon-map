a=al()["PhoneKey"]; out+=await set_options(a,{"HUD Description":"{input} HANDS / PHONE"})
for o in await options(a): 
    if o["name"] in("HUD Description","CreativeInput"): out.append(o["name"]+"="+o["currentValue"])
"\n".join(out)
