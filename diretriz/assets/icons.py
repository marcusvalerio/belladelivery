# Ícones Bella — grade 64, traço 4, pontas redondas. Estilo: ilustração chapada, traço grosso.
I={
'espaguete':'''<path d="M8 40h48"/><path d="M12 40c2 8 10 12 20 12s18-4 20-12"/><path d="M24 54h16"/>
<path d="M14 36c0-10 8-16 18-16s18 6 18 16"/><path d="M20 36c0-6 5-10 12-10s12 4 12 10"/><path d="M26 36c0-3 3-4 6-4s6 1 6 4"/><path d="M22 20c2-4 6-6 10-6"/>''',
'penne':'''<path d="M14 44 40 18l10 10-26 26z"/><path d="M22 36l10 10M28 30l10 10M34 24l8 8"/>''',
'farfalle':'''<path d="M32 32 12 18c-4 8-4 20 0 28z"/><path d="M32 32l20-14c4 8 4 20 0 28z"/><path d="M28 26c2 2 2 10 0 12M36 26c-2 2-2 10 0 12"/><circle cx="32" cy="32" r="3"/>''',
'rigatoni':'''<rect x="16" y="14" width="32" height="36" rx="6"/><path d="M24 16v32M32 16v32M40 16v32"/>''',
'ravioli':'''<rect x="14" y="14" width="36" height="36" rx="4"/><path d="M14 22h-2M14 32h-2M14 42h-2M50 22h2M50 32h2M50 42h2M22 14v-2M32 14v-2M42 14v-2M22 50v2M32 50v2M42 50v2"/><circle cx="32" cy="32" r="9"/>''',
'fusilli':'''<path d="M22 12c12 0 20 4 20 8s-20 4-20 8 20 4 20 8-20 4-20 8 20 4 20 8"/><path d="M22 12v40"/>''',
'tomate':'''<circle cx="32" cy="36" r="16"/><path d="M24 20c4 2 6 2 8 0 2 2 4 2 8 0M32 20v-6"/>''',
'manjericao':'''<path d="M32 54C14 46 12 26 32 12c20 14 18 34 0 42z"/><path d="M32 54V20M32 30l-8-6M32 40l8-6"/>''',
'alho':'''<path d="M32 12c-2 6-14 12-14 24a14 14 0 0 0 28 0c0-12-12-18-14-24z"/><path d="M28 50c-4-6-4-18 4-28M36 50c4-6 4-18-4-28"/>''',
'queijo':'''<path d="M10 42 44 18l10 24z"/><path d="M10 42v8h44v-8"/><circle cx="34" cy="34" r="3"/><circle cx="22" cy="40" r="2"/>''',
'bebida':'''<path d="M20 16h24l-3 36H23z"/><path d="M21 28h22"/><path d="M36 16l6-8"/>''',
'garfo':'''<path d="M32 30v24"/><path d="M24 10v12a8 8 0 0 0 16 0V10M32 10v14"/>''',
'sacola':'''<path d="M14 24h36l-3 28H17z"/><path d="M24 24v-4a8 8 0 0 1 16 0v4"/>''',
'moto':'''<circle cx="16" cy="44" r="7"/><circle cx="48" cy="44" r="7"/><path d="M16 44h14l8-14h8l2 14"/><path d="M38 30l-4-8h-6M12 30h14v8"/>''',
'vapor':'''<path d="M12 36h40c0 10-8 16-20 16s-20-6-20-16z"/><path d="M24 28c-3-3 3-6 0-10M32 28c-3-3 3-6 0-10M40 28c-3-3 3-6 0-10"/>''',
'pimenta':'''<path d="M20 22c8 0 28 6 30 26-12-2-30-10-30-26z"/><path d="M20 22c-2-4 0-8 4-10"/>''',
}
def svg(name,color='currentColor',size=64,sw=4):
    return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'
