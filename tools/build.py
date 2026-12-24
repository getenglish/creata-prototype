# Собирает dist/index.html: index.html со встроенным data.js
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd=lambda p:open(os.path.join(R,p),encoding='utf-8').read()
s=rd('index.html');t='<script src="data.js"></script>'
assert s.count(t)==1,'не найден <script src="data.js">'
open(os.path.join(R,'dist/index.html'),'w',encoding='utf-8').write(s.replace(t,'<script>\n'+rd('data.js')+'</script>'))
print('dist/index.html собран')
