import React from 'react';

export function CoverPhysicsArt() {
  return (
    <svg
      viewBox="0 0 420 220"
      className="w-full h-auto max-w-[440px] mx-auto"
      role="img"
      aria-label="نمودار مفهومی مدار الکتریکی و میدان الکترواستاتیک"
    >
      <defs>
        <linearGradient id="coverBlue" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#1E3A8A" />
          <stop offset="100%" stopColor="#0284C7" />
        </linearGradient>
        <linearGradient id="coverGold" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#B45309" />
          <stop offset="100%" stopColor="#D97706" />
        </linearGradient>
      </defs>

      {/* Subtle technical grid */}
      <g stroke="#CBD5E1" strokeWidth="0.6" strokeDasharray="3 4" opacity="0.6">
        <line x1="20" y1="40" x2="400" y2="40" />
        <line x1="20" y1="110" x2="400" y2="110" />
        <line x1="20" y1="180" x2="400" y2="180" />
        <line x1="110" y1="16" x2="110" y2="204" />
        <line x1="210" y1="16" x2="210" y2="204" />
        <line x1="310" y1="16" x2="310" y2="204" />
      </g>

      {/* Electric dipole field curves (Left) */}
      <g transform="translate(105, 110)">
        <circle cx="-36" cy="0" r="14" fill="#1E3A8A" />
        <text x="-36" y="5" textAnchor="middle" fill="#FFFFFF" fontSize="14" fontWeight="700" fontFamily="IBM Plex Mono">+</text>

        <circle cx="36" cy="0" r="14" fill="#B45309" />
        <text x="36" y="5" textAnchor="middle" fill="#FFFFFF" fontSize="14" fontWeight="700" fontFamily="IBM Plex Mono">−</text>

        <g fill="none" stroke="url(#coverBlue)" strokeWidth="1.4" opacity="0.85">
          <line x1="-22" y1="0" x2="22" y2="0" />
          <path d="M -30,-13 Q 0,-42 30,-13" />
          <path d="M -30,13 Q 0,42 30,13" />
          <path d="M -36,-14 Q 0,-74 36,-14" />
          <path d="M -36,14 Q 0,74 36,14" />
        </g>
        <text x="0" y="76" textAnchor="middle" fill="#475569" fontSize="10" fontFamily="IBM Plex Mono">E = F / q₀</text>
      </g>

      {/* Divider */}
      <line x1="210" y1="28" x2="210" y2="192" stroke="#CBD5E1" strokeWidth="1" />

      {/* Circuit schematic (Right) */}
      <g transform="translate(236, 46)">
        <rect x="0" y="14" width="150" height="96" rx="8" fill="none" stroke="#1E3A8A" strokeWidth="2.2" />
        {/* Resistor zigzag top */}
        <rect x="44" y="6" width="62" height="16" fill="#F8F6F1" />
        <polyline
          points="44,14 52,5 62,23 72,5 82,23 92,5 100,14 106,14"
          fill="none"
          stroke="url(#coverGold)"
          strokeWidth="2.4"
          strokeLinejoin="round"
        />
        <text x="75" y="-2" textAnchor="middle" fill="#B45309" fontSize="11" fontWeight="600" fontFamily="IBM Plex Mono">R = ρL / A</text>

        {/* Battery bottom */}
        <rect x="61" y="99" width="28" height="22" fill="#F8F6F1" />
        <line x1="68" y1="95" x2="68" y2="125" stroke="#1E3A8A" strokeWidth="2.8" />
        <line x1="82" y1="102" x2="82" y2="118" stroke="#1E3A8A" strokeWidth="4.2" />
        <text x="58" y="96" textAnchor="end" fill="#1E3A8A" fontSize="11" fontFamily="IBM Plex Mono">+</text>
        <text x="90" y="96" textAnchor="start" fill="#475569" fontSize="11" fontFamily="IBM Plex Mono">−</text>

        {/* Ammeter right */}
        <circle cx="150" cy="62" r="14" fill="#FFFFFF" stroke="#1E3A8A" strokeWidth="2" />
        <text x="150" y="66" textAnchor="middle" fill="#1E3A8A" fontSize="12" fontWeight="700" fontFamily="IBM Plex Mono">A</text>

        {/* Voltmeter parallel */}
        <path d="M 32,14 L 32,-16 L 118,-16 L 118,14" fill="none" stroke="#0284C7" strokeWidth="1.4" strokeDasharray="3 3" />
        <circle cx="75" cy="-16" r="11" fill="#FFFFFF" stroke="#0284C7" strokeWidth="1.8" />
        <text x="75" y="-12" textAnchor="middle" fill="#0284C7" fontSize="10" fontWeight="700" fontFamily="IBM Plex Mono">V</text>

        <text x="75" y="144" textAnchor="middle" fill="#475569" fontSize="10" fontFamily="IBM Plex Mono">V = I × R</text>
      </g>
    </svg>
  );
}

export function PhysicsDiagram({
  diagramKey,
}: {
  diagramKey:
    | 'ohm_triangle'
    | 'ammeter_voltmeter'
    | 'wire_resistance'
    | 'series_parallel'
    | 'electroscope_states'
    | 'electronic_symbols'
    | 'battery_symbols'
    | 'current_direction';
}) {
  switch (diagramKey) {
    case 'ohm_triangle':
      return (
        <svg viewBox="0 0 600 200" className="w-full h-auto max-w-[580px] mx-auto" role="img" aria-label="مثلث قانون اهم">
          {/* Main triangle */}
          <g transform="translate(30, 18)">
            <polygon points="90,8 176,158 4,158" fill="#EFF6FF" stroke="#1E3A8A" strokeWidth="3" strokeLinejoin="round" />
            <line x1="47" y1="84" x2="133" y2="84" stroke="#1E3A8A" strokeWidth="2.5" />
            <line x1="90" y1="84" x2="90" y2="158" stroke="#1E3A8A" strokeWidth="2.5" />
            <text x="90" y="64" textAnchor="middle" fill="#1E3A8A" fontSize="28" fontWeight="800" fontFamily="IBM Plex Mono">V</text>
            <text x="58" y="132" textAnchor="middle" fill="#B45309" fontSize="26" fontWeight="800" fontFamily="IBM Plex Mono">I</text>
            <text x="122" y="132" textAnchor="middle" fill="#0F766E" fontSize="26" fontWeight="800" fontFamily="IBM Plex Mono">R</text>
          </g>
          {/* Three derived formulas */}
          <g transform="translate(245, 24)" fontFamily="IBM Plex Mono">
            <rect x="0" y="0" width="320" height="44" rx="8" fill="#FFFFFF" stroke="#E2E8F0" strokeWidth="1.2" />
            <text x="18" y="28" fill="#1E3A8A" fontSize="18" fontWeight="700">V = I × R</text>
            <text x="304" y="27" textAnchor="end" fill="#475569" fontSize="13" fontFamily="Vazirmatn">V را بپوشان (ولت)</text>

            <rect x="0" y="56" width="320" height="44" rx="8" fill="#FFFFFF" stroke="#E2E8F0" strokeWidth="1.2" />
            <text x="18" y="84" fill="#B45309" fontSize="18" fontWeight="700">I = V / R</text>
            <text x="304" y="83" textAnchor="end" fill="#475569" fontSize="13" fontFamily="Vazirmatn">I را بپوشان (آمپر)</text>

            <rect x="0" y="112" width="320" height="44" rx="8" fill="#FFFFFF" stroke="#E2E8F0" strokeWidth="1.2" />
            <text x="18" y="140" fill="#0F766E" fontSize="18" fontWeight="700">R = V / I</text>
            <text x="304" y="139" textAnchor="end" fill="#475569" fontSize="13" fontFamily="Vazirmatn">R را بپوشان (اهم Ω)</text>
          </g>
        </svg>
      );

    case 'ammeter_voltmeter':
      return (
        <svg viewBox="0 0 600 185" className="w-full h-auto max-w-[580px] mx-auto" role="img" aria-label="نحوه بستن ولت‌سنج و آمپرسنج">
          <rect x="110" y="65" width="380" height="90" rx="8" fill="none" stroke="#1E2E8A" strokeWidth="2.4" />
          {/* Lamp/Resistor */}
          <rect x="255" y="50" width="90" height="30" fill="#FFFFFF" />
          <polyline
            points="255,65 268,52 280,78 292,52 304,78 316,52 328,78 340,65 345,65"
            fill="none"
            stroke="#B45309"
            strokeWidth="2.5"
          />
          <text x="300" y="96" textAnchor="middle" fill="#475569" fontSize="12" fontFamily="Vazirmatn">مصرف‌کننده (مقاومت / لامپ)</text>

          {/* Voltmeter parallel */}
          <path d="M 225,65 L 225,22 L 375,22 L 375,65" fill="none" stroke="#0284C7" strokeWidth="2" />
          <circle cx="300" cy="22" r="18" fill="#E0F2FE" stroke="#0284C7" strokeWidth="2.4" />
          <text x="300" y="27" textAnchor="middle" fill="#0369A1" fontSize="15" fontWeight="800" fontFamily="IBM Plex Mono">V</text>
          <text x="480" y="26" fill="#0369A1" fontSize="12" fontWeight="600" fontFamily="Vazirmatn">موازی (مقاومت زیاد)</text>

          {/* Ammeter series */}
          <circle cx="110" cy="110" r="18" fill="#FEF3C7" stroke="#B45309" strokeWidth="2.4" />
          <text x="110" y="115" textAnchor="middle" fill="#92400E" fontSize="15" fontWeight="800" fontFamily="IBM Plex Mono">A</text>
          <text x="80" y="115" textAnchor="end" fill="#92400E" fontSize="12" fontWeight="600" fontFamily="Vazirmatn">سری (مقاومت کم)</text>

          {/* Battery */}
          <rect x="286" y="140" width="28" height="30" fill="#FFFFFF" />
          <line x1="292" y1="136" x2="292" y2="174" stroke="#1E3A8A" strokeWidth="2.8" />
          <line x1="308" y1="145" x2="308" y2="165" stroke="#1E3A8A" strokeWidth="4.4" />
          <text x="278" y="150" textAnchor="end" fill="#1E3A8A" fontSize="13" fontFamily="IBM Plex Mono">+</text>
          <text x="320" y="150" textAnchor="start" fill="#475569" fontSize="13" fontFamily="IBM Plex Mono">−</text>
        </svg>
      );

    case 'wire_resistance':
      return (
        <svg viewBox="0 0 600 155" className="w-full h-auto max-w-[580px] mx-auto" role="img" aria-label="عوامل مؤثر بر مقاومت سیم">
          {/* Cylinder */}
          <rect x="85" y="42" width="230" height="58" fill="#DBEAFE" stroke="#1E3A8A" strokeWidth="2" />
          <ellipse cx="85" cy="71" rx="16" ry="29" fill="#93C5FD" stroke="#1E3A8A" strokeWidth="2" />
          <ellipse cx="315" cy="71" rx="16" ry="29" fill="#DBEAFE" stroke="#1E3A8A" strokeWidth="2" />
          <text x="85" y="76" textAnchor="middle" fill="#1E3A8A" fontSize="18" fontWeight="700" fontFamily="IBM Plex Mono">A</text>
          <text x="200" y="77" textAnchor="middle" fill="#1E3A8A" fontSize="22" fontWeight="700" fontFamily="IBM Plex Mono">ρ</text>
          <line x1="85" y1="120" x2="315" y2="120" stroke="#475569" strokeWidth="1.8" />
          <line x1="85" y1="112" x2="85" y2="128" stroke="#475569" strokeWidth="1.8" />
          <line x1="315" y1="112" x2="315" y2="128" stroke="#475569" strokeWidth="1.8" />
          <text x="200" y="139" textAnchor="middle" fill="#1E3A8A" fontSize="14" fontWeight="700" fontFamily="IBM Plex Mono">L (m)</text>

          {/* Rules right */}
          <g transform="translate(360, 34)" fontFamily="Vazirmatn" fontSize="13">
            <text x="210" y="14" textAnchor="end" fill="#1E3A8A" fontWeight="700">سیم بلندتر (L↑) ← مقاومت بیشتر</text>
            <text x="210" y="46" textAnchor="end" fill="#0F766E" fontWeight="700">سیم ضخیم‌تر (A↑) ← مقاومت کمتر</text>
            <text x="210" y="78" textAnchor="end" fill="#B45309" fontWeight="700">مقاومت ویژه بیشتر (ρ↑) ← مقاومت بیشتر</text>
            <text x="210" y="110" textAnchor="end" fill="#64748B" fontSize="11.5">مستقل از V و I · وابسته به جنس و دما</text>
          </g>
        </svg>
      );

    case 'series_parallel':
      return (
        <svg viewBox="0 0 600 185" className="w-full h-auto max-w-[580px] mx-auto" role="img" aria-label="مدار متوالی و موازی">
          {/* Series */}
          <g transform="translate(20, 12)">
            <text x="125" y="16" textAnchor="middle" fill="#1E3A8A" fontSize="14" fontWeight="700" fontFamily="Vazirmatn">مدار متوالی (سری)</text>
            <rect x="20" y="34" width="210" height="90" rx="6" fill="none" stroke="#1E3A8A" strokeWidth="2.2" />
            <rect x="42" y="25" width="44" height="18" fill="#EFF6FF" stroke="#1E3A8A" strokeWidth="1.6" rx="3" />
            <text x="64" y="38" textAnchor="middle" fill="#1E3A8A" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">R₁</text>
            <rect x="103" y="25" width="44" height="18" fill="#EFF6FF" stroke="#1E3A8A" strokeWidth="1.6" rx="3" />
            <text x="125" y="38" textAnchor="middle" fill="#1E3A8A" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">R₂</text>
            <rect x="164" y="25" width="44" height="18" fill="#EFF6FF" stroke="#1E3A8A" strokeWidth="1.6" rx="3" />
            <text x="186" y="38" textAnchor="middle" fill="#1E3A8A" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">R₃</text>
            <rect x="115" y="114" width="20" height="20" fill="#FFFFFF" />
            <line x1="120" y1="112" x2="120" y2="136" stroke="#1E3A8A" strokeWidth="2.5" />
            <line x1="130" y1="118" x2="130" y2="130" stroke="#1E3A8A" strokeWidth="3.8" />
            <text x="125" y="158" textAnchor="middle" fill="#475569" fontSize="12" fontWeight="600" fontFamily="IBM Plex Mono">R_T = R₁ + R₂ + R₃</text>
          </g>

          {/* Parallel */}
          <g transform="translate(320, 12)">
            <text x="130" y="16" textAnchor="middle" fill="#B45309" fontSize="14" fontWeight="700" fontFamily="Vazirmatn">مدار موازی</text>
            <path d="M 20,76 L 55,76 L 55,34 L 205,34 L 205,76 L 240,76 L 240,124 L 20,124 Z" fill="none" stroke="#B45309" strokeWidth="2.2" />
            <line x1="55" y1="76" x2="205" y2="76" stroke="#B45309" strokeWidth="2.2" />
            <line x1="55" y1="76" x2="55" y2="102" stroke="#B45309" strokeWidth="2.2" />
            <line x1="55" y1="102" x2="205" y2="102" stroke="#B45309" strokeWidth="2.2" />
            <line x1="205" y1="76" x2="205" y2="102" stroke="#B45309" strokeWidth="2.2" />
            <circle cx="55" cy="76" r="3.5" fill="#B45309" />
            <circle cx="205" cy="76" r="3.5" fill="#B45309" />

            <rect x="108" y="25" width="44" height="18" fill="#FEF3C7" stroke="#B45309" strokeWidth="1.6" rx="3" />
            <text x="130" y="38" textAnchor="middle" fill="#92400E" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">R₁</text>
            <rect x="108" y="67" width="44" height="18" fill="#FEF3C7" stroke="#B45309" strokeWidth="1.6" rx="3" />
            <text x="130" y="80" textAnchor="middle" fill="#92400E" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">R₂</text>
            <rect x="108" y="93" width="44" height="18" fill="#FEF3C7" stroke="#B45309" strokeWidth="1.6" rx="3" />
            <text x="130" y="106" textAnchor="middle" fill="#92400E" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">R₃</text>

            <rect x="120" y="114" width="20" height="20" fill="#FFFFFF" />
            <line x1="125" y1="112" x2="125" y2="136" stroke="#B45309" strokeWidth="2.5" />
            <line x1="135" y1="118" x2="135" y2="130" stroke="#B45309" strokeWidth="3.8" />
            <text x="130" y="158" textAnchor="middle" fill="#475569" fontSize="12" fontWeight="600" fontFamily="IBM Plex Mono">1/R_T = 1/R₁ + 1/R₂ + 1/R₃</text>
          </g>
        </svg>
      );

    case 'current_direction':
      return (
        <svg viewBox="0 0 600 165" className="w-full h-auto max-w-[580px] mx-auto" role="img" aria-label="جهت قراردادی جریان الکتریکی">
          <rect x="90" y="45" width="420" height="84" rx="14" fill="none" stroke="#334155" strokeWidth="2.6" />
          {/* Battery top */}
          <rect x="240" y="27" width="120" height="36" rx="6" fill="#1E3A8A" />
          <rect x="240" y="27" width="38" height="36" rx="6" fill="#B45309" />
          <text x="259" y="51" textAnchor="middle" fill="#FFFFFF" fontSize="20" fontWeight="700" fontFamily="IBM Plex Mono">+</text>
          <text x="330" y="50" textAnchor="middle" fill="#FFFFFF" fontSize="20" fontWeight="700" fontFamily="IBM Plex Mono">−</text>
          {/* Lamp bottom */}
          <circle cx="300" cy="129" r="18" fill="#FEF3C7" stroke="#B45309" strokeWidth="2.4" />
          <line x1="288" y1="117" x2="312" y2="141" stroke="#B45309" strokeWidth="2" />
          <line x1="312" y1="117" x2="288" y2="141" stroke="#B45309" strokeWidth="2" />
          {/* Conventional current arrows */}
          <text x="165" y="34" textAnchor="middle" fill="#0284C7" fontSize="12" fontWeight="700" fontFamily="Vazirmatn">← جریان قراردادی (I)</text>
          <text x="435" y="34" textAnchor="middle" fill="#B45309" fontSize="12" fontWeight="700" fontFamily="Vazirmatn">حرکت الکترون‌ها (e⁻) ←</text>
          <text x="300" y="160" textAnchor="middle" fill="#1E3A8A" fontSize="12" fontWeight="600" fontFamily="Vazirmatn">در مدار خارجی: جهت قراردادی از + به − و حرکت واقعی الکترون‌ها از − به +</text>
        </svg>
      );

    case 'electroscope_states':
      return (
        <svg viewBox="0 0 600 175" className="w-full h-auto max-w-[580px] mx-auto" role="img" aria-label="حالات الکتروسکوپ">
          {[
            { x: 95, label: '۱) خنثی', cap: '', leaf: 'closed', rod: '' },
            { x: 235, label: '۲) القای میله منفی', cap: '+ +', leaf: 'open', rod: '− − −', leafSign: '−' },
            { x: 375, label: '۳) اتصال به زمین', cap: '+ +', leaf: 'closed', rod: '− − −', ground: true },
            { x: 510, label: '۴) قطع زمین و دور کردن', cap: '+ +', leaf: 'open', rod: '', leafSign: '+' },
          ].map((st) => (
            <g key={st.label} transform={`translate(${st.x}, 18)`}>
              {/* Rod */}
              {st.rod && (
                <g>
                  <rect x="-46" y="-2" width="38" height="12" rx="2" fill="#FEF3C7" stroke="#B45309" strokeWidth="1.5" />
                  <text x="-27" y="8" textAnchor="middle" fill="#92400E" fontSize="8.5" fontFamily="IBM Plex Mono">{st.rod}</text>
                </g>
              )}
              {/* Electroscope */}
              <line x1="-22" y1="24" x2="22" y2="24" stroke="#1E3A8A" strokeWidth="3.2" strokeLinecap="round" />
              <line x1="0" y1="24" x2="0" y2="86" stroke="#1E3A8A" strokeWidth="2.4" />
              {st.leaf === 'closed' ? (
                <>
                  <line x1="0" y1="86" x2="-4" y2="122" stroke="#1E3A8A" strokeWidth="2" />
                  <line x1="0" y1="86" x2="4" y2="122" stroke="#1E3A8A" strokeWidth="2" />
                </>
              ) : (
                <>
                  <line x1="0" y1="86" x2="-22" y2="118" stroke="#1E3A8A" strokeWidth="2" />
                  <line x1="0" y1="86" x2="22" y2="118" stroke="#1E3A8A" strokeWidth="2" />
                  <text x="-26" y="128" fill="#B45309" fontSize="12" fontWeight="700" fontFamily="IBM Plex Mono">{st.leafSign}</text>
                  <text x="19" y="128" fill="#B45309" fontSize="12" fontWeight="700" fontFamily="IBM Plex Mono">{st.leafSign}</text>
                </>
              )}
              {st.cap && <text x="0" y="18" textAnchor="middle" fill="#0F766E" fontSize="11" fontWeight="700" fontFamily="IBM Plex Mono">{st.cap}</text>}
              {st.ground && (
                <g stroke="#0F766E" strokeWidth="1.6">
                  <line x1="22" y1="24" x2="42" y2="24" />
                  <line x1="42" y1="24" x2="42" y2="96" />
                  <line x1="33" y1="96" x2="51" y2="96" />
                  <line x1="36" y1="101" x2="48" y2="101" />
                  <line x1="39" y1="106" x2="45" y2="106" />
                </g>
              )}
              <text x="0" y="146" textAnchor="middle" fill="#334155" fontSize="11" fontWeight="600" fontFamily="Vazirmatn">{st.label}</text>
            </g>
          ))}
        </svg>
      );

    case 'electronic_symbols':
      return (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
          {[
            { n: '1', name: 'مقاومت (Resistor)', svg: <polyline points="8,16 26,16 32,7 40,25 48,7 56,25 64,7 72,25 78,16 96,16" fill="none" stroke="#1E3A8A" strokeWidth="2.2" /> },
            { n: '2', name: 'سلف / القاگر (Inductor)', svg: <path d="M8,16 H26 Q32,2 38,16 Q44,2 50,16 Q56,2 62,16 Q68,2 74,16 H96" fill="none" stroke="#1E3A8A" strokeWidth="2.2" /> },
            { n: '3', name: 'خازن (Capacitor)', svg: <g stroke="#1E3A8A" strokeWidth="2.2"><line x1="8" y1="16" x2="44" y2="16" /><line x1="44" y1="5" x2="44" y2="27" /><line x1="58" y1="5" x2="58" y2="27" /><line x1="58" y1="16" x2="96" y2="16" /></g> },
            { n: '4', name: 'آمپرمتر (Ammeter)', svg: <g><line x1="8" y1="16" x2="36" y2="16" stroke="#1E3A8A" strokeWidth="2" /><circle cx="52" cy="16" r="13" fill="#EFF6FF" stroke="#1E3A8A" strokeWidth="2" /><text x="52" y="21" textAnchor="middle" fill="#1E3A8A" fontSize="13" fontWeight="700">A</text><line x1="68" y1="16" x2="96" y2="16" stroke="#1E3A8A" strokeWidth="2" /></g> },
            { n: '5', name: 'ولتمتر (Voltmeter)', svg: <g><line x1="8" y1="16" x2="36" y2="16" stroke="#0284C7" strokeWidth="2" /><circle cx="52" cy="16" r="13" fill="#E0F2FE" stroke="#0284C7" strokeWidth="2" /><text x="52" y="21" textAnchor="middle" fill="#0369A1" fontSize="13" fontWeight="700">V</text><line x1="68" y1="16" x2="96" y2="16" stroke="#0284C7" strokeWidth="2" /></g> },
            { n: '6', name: 'کلید باز (Switch)', svg: <g stroke="#1E3A8A" strokeWidth="2.2"><line x1="8" y1="18" x2="34" y2="18" /><circle cx="37" cy="18" r="3" fill="#FFF" /><line x1="40" y1="17" x2="64" y2="7" /><circle cx="67" cy="18" r="3" fill="#FFF" /><line x1="70" y1="18" x2="96" y2="18" /></g> },
            { n: '7', name: 'فیوز (Fuse)', svg: <g fill="none" stroke="#B45309" strokeWidth="2.2"><line x1="8" y1="16" x2="28" y2="16" /><path d="M28,16 Q40,3 52,16 Q64,29 76,16" /><line x1="76" y1="16" x2="96" y2="16" /></g> },
            { n: '8', name: 'باتری (Battery)', svg: <g stroke="#1E3A8A" strokeWidth="2.2"><line x1="8" y1="16" x2="38" y2="16" /><line x1="38" y1="4" x2="38" y2="28" /><line x1="46" y1="10" x2="46" y2="22" strokeWidth="3.5" /><line x1="56" y1="4" x2="56" y2="28" /><line x1="64" y1="10" x2="64" y2="22" strokeWidth="3.5" /><line x1="64" y1="16" x2="96" y2="16" /></g> },
            { n: '9', name: 'دیود (Diode)', svg: <g stroke="#1E3A8A" strokeWidth="2"><line x1="8" y1="16" x2="40" y2="16" /><polygon points="40,6 40,26 60,16" fill="#1E3A8A" /><line x1="62" y1="6" x2="62" y2="26" strokeWidth="2.5" /><line x1="62" y1="16" x2="96" y2="16" /></g> },
            { n: '10', name: 'دیود نوری (LED)', svg: <g stroke="#0F766E" strokeWidth="2"><line x1="8" y1="18" x2="40" y2="18" /><polygon points="40,9 40,27 58,18" fill="#0F766E" /><line x1="60" y1="9" x2="60" y2="27" /><line x1="60" y1="18" x2="96" y2="18" /><line x1="54" y1="8" x2="64" y2="2" /><line x1="62" y1="10" x2="72" y2="4" /></g> },
            { n: '11', name: 'ترانسفورماتور', svg: <g fill="none" stroke="#1E3A8A" strokeWidth="2"><path d="M10,16 H26 Q34,12 26,8 Q34,4 26,16" /><line x1="48" y1="4" x2="48" y2="28" /><line x1="54" y1="4" x2="54" y2="28" /><path d="M92,16 H76 Q68,12 76,8 Q68,4 76,16" /></g> },
          ].map((item) => (
            <div key={item.n} className="flex items-center justify-between gap-3 px-3 py-2 rounded-lg border border-stone-200 bg-white print-avoid-break">
              <div className="min-w-0">
                <span className="text-xs font-mono text-stone-400 ml-1">{item.n}.</span>
                <span className="text-xs font-semibold text-stone-800">{item.name}</span>
              </div>
              <svg viewBox="0 0 104 32" className="w-24 h-8 shrink-0">
                {item.svg}
              </svg>
            </div>
          ))}
        </div>
      );

    case 'battery_symbols':
      return (
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
          {[
            { name: 'پیل / باتری', svg: <g stroke="#1E3A8A" strokeWidth="2.4"><line x1="8" y1="22" x2="40" y2="22" /><line x1="40" y1="6" x2="40" y2="38" /><line x1="54" y1="13" x2="54" y2="31" strokeWidth="4" /><line x1="54" y1="22" x2="92" y2="22" /></g> },
            { name: 'بسته باتری (سری)', svg: <g stroke="#1E3A8A" strokeWidth="2.2"><line x1="6" y1="22" x2="28" y2="22" /><line x1="28" y1="8" x2="28" y2="36" /><line x1="38" y1="14" x2="38" y2="30" strokeWidth="3.6" /><line x1="50" y1="8" x2="50" y2="36" /><line x1="60" y1="14" x2="60" y2="30" strokeWidth="3.6" /><line x1="60" y1="22" x2="94" y2="22" /></g> },
            { name: 'باتری با علامت قطب', svg: <g stroke="#1E3A8A" strokeWidth="2.2"><line x1="8" y1="22" x2="40" y2="22" /><line x1="40" y1="8" x2="40" y2="36" /><line x1="54" y1="14" x2="54" y2="30" strokeWidth="3.8" /><line x1="54" y1="22" x2="92" y2="22" /><text x="27" y="16" fontSize="12" fill="#B45309" stroke="none" fontWeight="700">+</text><text x="64" y="16" fontSize="12" fill="#475569" stroke="none" fontWeight="700">−</text></g> },
            { name: 'منبع ولتاژ متغیر', svg: <g stroke="#1E3A8A" strokeWidth="2.2"><line x1="8" y1="22" x2="40" y2="22" /><line x1="40" y1="8" x2="40" y2="36" /><line x1="54" y1="14" x2="54" y2="30" strokeWidth="3.8" /><line x1="54" y1="22" x2="92" y2="22" /><line x1="30" y1="36" x2="68" y2="6" stroke="#B45309" strokeWidth="2" /></g> },
          ].map((b) => (
            <div key={b.name} className="p-3 rounded-lg border border-stone-200 bg-white text-center print-avoid-break">
              <svg viewBox="0 0 100 44" className="w-24 h-11 mx-auto mb-1">{b.svg}</svg>
              <div className="text-xs font-semibold text-stone-700">{b.name}</div>
            </div>
          ))}
        </div>
      );
  }
}
