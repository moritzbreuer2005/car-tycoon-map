A=al()
for o in await options(A["PhoneKey"],"CreativeInput"): out.append(" / ".join(v["value"] for v in o["allowedValues"]))
for o in await options(A["PhoneKey"],"HUD Description"): out.append(str(o)[:600])
"\n".join(out)
