"""Ajusta o fator de uma preparação em toda a base: §2, §3, §4, §6 (ficha escalada), §9.2 e histórico (§5 e ficha)."""
import re
def br(x,d=0):
    s=f"{x:,.{d}f}".replace(",","X").replace(".",",").replace("X",".")
    return s
def scale_qty(txt,r):
    m=re.match(r"([\d.,]+)(\s*)(kg|g|ml|L|l|un)\b(.*)",txt.strip())
    if not m: return txt
    raw=m.group(1); v=float(raw.replace(",",".")) if "," in raw else float(raw)
    nv=v*r; u=m.group(3)
    if u in("kg","L","l"): out=f"{nv:.3f}".replace(".",",")
    elif u=="un": out=f"{nv:.1f}".replace(".",",").replace(",0","")
    else: out=(f"{nv:.1f}".replace(".",",").replace(",0","") if nv<100 else f"{round(nv)}")
    return f"{out}{m.group(2) or ' '}{u}{m.group(4)}"
def ajusta(s,nome,old,new,data,motivo,origem="aferido"):
    r=new/old
    oldtxt=(f"{old:g}").replace(".",".")
    # §3 e §4 (tabelas)
    pat=re.compile(r"(\| "+re.escape(nome)+r" \| [^|\n]*\| )"+re.escape(oldtxt)+r"( \|)")
    s,n3=pat.subn(lambda m:m.group(1)+f"{new:g}"+m.group(2),s)
    pat4=re.compile(r"(\| "+re.escape(nome)+r" \| [^|\n]+\| [^|\n]+\| )"+re.escape(oldtxt)+r"( \| )([^|\n]*)")
    s,n4=pat4.subn(lambda m:m.group(1)+f"{new:g}"+m.group(2)+f"{br(new)} g cru por kg pronto · aferido em produção real ({data}): {motivo} · antes: "+m.group(3).strip(),s)
    # §2 tabela mestre (texto)
    pat2=re.compile(r"^("+re.escape(nome)+r" .+? )([\d.,]+) g ([\d.]+) kg (\w+)$",re.M)
    def f2(m):
        return f"{m.group(1)}{br(new)} g {1000/new:.2f} kg {origem}"
    s,n2=pat2.subn(f2,s)
    # §6 ficha
    i=s.find("\n#### "+nome+"\n")
    nf=0
    if i>=0:
        j=s.find("\n#### ",i+5); blk=s[i:j]
        blk=re.sub(r"\*\*Fator: [\d.,]+ (g|ml) de ([^*]+?) por 1 kg pronto[^*]*\*\*",
                   lambda m:f"**Fator: {br(new)} {m.group(1)} de {m.group(2)} por 1 kg pronto · 1 kg cru rende {1000/new:.2f} kg**",blk,1)
        lines=blk.split("\n"); out=[]; intab=False
        for l in lines:
            if l.startswith("| ") and "Ingrediente" not in l and not l.startswith("|---"):
                c=l.strip("|").split("|")
                if len(c)>=2:
                    c[1]=" "+scale_qty(c[1],r)+" "
                    l="|"+"|".join(c)+"|"
            out.append(l)
        blk="\n".join(out)
        h=f"- {data}: {br(old,1).rstrip('0').rstrip(',')} → {br(new)} g/kg ({(r-1)*100:+.0f}%) · {motivo} Todos os ingredientes proporcionais."
        if "**Histórico de ajustes:**" in blk:
            blk=blk.replace("**Histórico de ajustes:**","**Histórico de ajustes:**\n"+h,1)
        else:
            blk=blk.rstrip("\n")+"\n\n**Histórico de ajustes:**\n"+h+"\n"
        s=s[:i]+blk+s[j:]; nf=1
    # §9.2 situacionais
    k=s.find("**"+nome+"** · principal:")
    n9=0
    if k>=0:
        e=s.find("\n\n",k); blk=s[k:e]
        blk=re.sub(r"cru [\d.,]+ g por kg pronto",f"cru {round(new)} g por kg pronto",blk,1)
        blk="\n".join((re.sub(r": ([\d.]+) (g|ml|un) por kg",lambda m:f": {float(m.group(1))*r:.1f} {m.group(2)} por kg",l) if l.startswith("- ") else l) for l in blk.split("\n"))
        s=s[:k]+blk+s[e:]; n9=1
    return s,(n2,n3,n4,nf,n9)
