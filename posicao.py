def centrar(jan, larg, alt):
    larguratela= jan.winfo_screenwidth() // 2
    alturatela= jan.winfo_screenheight() // 2
    janelalargura= larg // 2
    janelaaltura=  alt // 2
    posx= larguratela - janelalargura
    posy= alturatela - janelaaltura

    return f"{larg}x{alt}+{posx}+{posy}"