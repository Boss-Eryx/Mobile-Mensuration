"""Floor tiles narration, firmer reading. Same words as the approved script; only tags and punctuation differ."""
import re,sys
sys.path.insert(0,'tools')
T="""[confidently] Four by three meters na kuwarto. [curious] Ilang tiles ang kailangan? [firmly] Kung labindalawa ang sagot mo, kulang ka ng pitumpu't isa.

[confidently] Sukatin muna ang sahig. Haba, apat na metro. Lapad, tatlo. Apat times tatlo: labindalawang square meters.

Ngayon, ang tile. Forty by forty centimeters. Gawin munang metro: zero point four times zero point four. Zero point one six square meter lang bawat isa.

Hatiin ang sahig sa sukat ng tile. Twelve divided by zero point one six: pitumpu't lima.

[firmly] Pero HUWAG munang bumili ng pitumpu't lima. Sa lapad na tatlong metro, pito't kalahating tile ang kasya. May puputulin, at may puwedeng mabasag.

[confidently] Kaya magdagdag ng mga sampung porsiyento: walumpu't tatlong tiles. Kung diagonal ang latag, mga labinlimang porsiyento.

Kung anim ang laman ng kahon: eighty-three divided by six. Labing-apat na kahon. Laging pataas ang bilang.

[firmly] Bilhin nang sabay-sabay, at tingnan kung pareho ang batch number. Baka magkaiba ang kulay.

[warmly] I-save mo ito bago pumunta sa tindahan. Gaano kalaki ang kuwarto mo? I-comment ang haba at lapad. Kuwentahin natin!"""
if __name__=='__main__':
    n=re.findall(r'Narration: (.*)',open('episodes/PRACTICAL-01-Floor-Tiles/SCRIPT.txt',encoding='utf-8-sig').read())
    w=lambda s:re.findall(r"[\w'-]+",re.sub(r'\[.*?\]','',s).lower())
    print('same words:',w(T)==w(' '.join(n)),len(T),'characters');print(T)
