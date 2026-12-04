"""Modelos CadQuery reales; todos los parámetros se expresan en mm salvo dientes/ángulos."""
import math

DEFAULTS={
 "cube":{"width":20,"depth":20,"height":20},
 "bracket":{"width":40,"depth":30,"height":30,"wall":4,"hole_diameter":5,"hole_spacing":20},
 "enclosure":{"width":60,"depth":40,"height":25,"wall":2,"clearance":0.3,"lid_thickness":2,"lip_height":3},
 "gear":{"module":2,"teeth":20,"pressure_angle":20,"height":6,"bore_diameter":5,"backlash":0.1},
 "cable":{"width":60,"depth":16,"height":12,"slots":4,"cable_diameter":5,"wall":2},
 "assembly":{"width":24,"depth":24,"height":10,"pin_diameter":8,"pin_height":6,"clearance":0.3},
 "photo":{"width":40,"depth":20,"height":3},
}

def parameters(kind, supplied):
    p=DEFAULTS[kind].copy()
    unknown=set(supplied)-set(p)
    if unknown: raise ValueError(f"Parámetros desconocidos: {sorted(unknown)}")
    p.update(supplied)
    for key,value in p.items():
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):
            raise ValueError(f"Parámetro no numérico/finito: {key}")
        if key in {"clearance","backlash"}:
            if value < 0: raise ValueError(f"{key} no puede ser negativo")
        elif value<=0: raise ValueError(f"{key} debe ser positivo")
    if any(v>10000 for v in p.values()): raise ValueError("Parámetro excede límites de recursos")
    return p

def gear_outline(module, teeth, pressure_angle, backlash):
    """Flancos de evolvente discretizados; raíz sin trocoide, no certifica engrane cargado."""
    z=int(teeth)
    if z != teeth or not 8<=z<=200 or not 10<=pressure_angle<=35:
        raise ValueError("8–200 dientes enteros; ángulo de presión 10–35 grados")
    pitch=module*z/2
    base=pitch*math.cos(math.radians(pressure_angle))
    root=max(module/2,pitch-1.25*module)
    tip=pitch+module
    half=math.pi/(2*z)-backlash/(2*pitch)
    if half <= 0: raise ValueError("Backlash excesivo")
    def involute(r):
        t=math.sqrt(max(0,(r/base)**2-1))
        return t-math.atan(t)
    inv_pitch=involute(pitch)
    points=[]
    for tooth in range(z):
        center=2*math.pi*tooth/z
        radii=[root]+[max(root,base)+(tip-max(root,base))*i/12 for i in range(13)]
        for radius in radii:
            theta=center-half-inv_pitch+involute(radius)
            points.append((radius*math.cos(theta),radius*math.sin(theta)))
        for radius in reversed(radii):
            theta=center+half+inv_pitch-involute(radius)
            points.append((radius*math.cos(theta),radius*math.sin(theta)))
    return points

def build(kind, supplied=None):
    import cadquery as cq
    p=parameters(kind,supplied or {})
    def box(w,d,h): return cq.Workplane("XY").box(w,d,h,centered=(True,True,False))
    if kind in {"cube","photo"}:
        parts={"modelo":box(p["width"],p["depth"],p["height"])}
    elif kind=="bracket":
        w,d,h,t=(p[k] for k in ("width","depth","height","wall"))
        diameter,spacing=p["hole_diameter"],p["hole_spacing"]
        if t>=min(d,h) or spacing+diameter>=w or diameter>=min(d-t,h-t): raise ValueError("Soporte: espesor o agujeros fuera de caras")
        base=box(w,d,t)
        vertical=box(w,t,h).translate((0,-d/2+t/2,0))
        shape=base.union(vertical)
        for x in [-spacing/2,spacing/2]:
            cut=cq.Workplane("XY").center(x,t/2).circle(diameter/2).extrude(t+2).translate((0,0,-1))
            side=cq.Workplane("XZ").center(x,(h+t)/2).circle(diameter/2).extrude(d+2,both=True)
            shape=shape.cut(cut).cut(side)
        parts={"soporte":shape}
    elif kind=="enclosure":
        w,d,h,t,c,lt,lh=(p[k] for k in ("width","depth","height","wall","clearance","lid_thickness","lip_height"))
        if min(w,d)<=4*t+2*c or h<=t+lh: raise ValueError("Gabinete sin espacio interior")
        base=box(w,d,h).cut(box(w-2*t,d-2*t,h).translate((0,0,t)))
        lip=box(w-2*t-2*c,d-2*t-2*c,lh).cut(box(w-4*t-2*c,d-4*t-2*c,lh+1))
        lid=box(w,d,lt).union(lip.translate((0,0,lt)))
        parts={"base":base,"tapa":lid}
    elif kind=="gear":
        points=gear_outline(p["module"],p["teeth"],p["pressure_angle"],p["backlash"])
        root=p["module"]*p["teeth"]/2-1.25*p["module"]
        if p["bore_diameter"]>=2*root: raise ValueError("Perforación mayor a raíz")
        gear=cq.Workplane("XY").polyline(points).close().extrude(p["height"])
        gear=gear.cut(cq.Workplane("XY").circle(p["bore_diameter"]/2).extrude(p["height"]))
        parts={"engranaje":gear}
    elif kind=="cable":
        w,d,h,t=(p[k] for k in ("width","depth","height","wall"))
        slots=int(p["slots"])
        if slots!=p["slots"] or not 1<=slots<=100: raise ValueError("1–100 ranuras enteras")
        r=p["cable_diameter"]/2
        if w/slots<=2*r+t or h<=2*r+t or d<=t: raise ValueError("No caben ranuras con pared mínima")
        shape=box(w,d,h)
        for i in range(slots):
            x=-w/2+w*(i+0.5)/slots
            bore=cq.Workplane("XZ").center(x,h-r-t/2).circle(r).extrude(d+2,both=True)
            opening=box(1.4*r,d+2,r+t).translate((x,0,h-r-t/2))
            shape=shape.cut(bore).cut(opening)
        parts={"organizador":shape}
    elif kind=="assembly":
        w,d,h,diam,ph,c=(p[k] for k in ("width","depth","height","pin_diameter","pin_height","clearance"))
        if diam+2*c>=min(w,d) or ph>=h: raise ValueError("Pin o holgura fuera de límites")
        male=box(w,d,h).union(cq.Workplane("XY").circle(diam/2).extrude(ph).translate((0,0,h)))
        female=box(w,d,h).cut(cq.Workplane("XY").circle(diam/2+c).extrude(ph+c))
        parts={"macho":male,"hembra":female}
    for name,obj in parts.items():
        if not obj.val().isValid() or obj.val().Volume()<=0:
            raise ValueError(f"BRep inválido: {name}")
    return parts,p
