import os
os.makedirs('/output', exist_ok=True)
entry = "I did not lose money, I paid tuition to the market and the diploma is this screenshot."
open('/output/entry.txt','w').write(entry)
print(entry)





