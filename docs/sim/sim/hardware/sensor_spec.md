# Hardware Spec (Proposed)

## Tier 0 — Phone (TRL 4, published)

- Smartphone camera + LED
- Detects: hematuria, albuminuria, pH (colorimetric)
- Reference: SpectraPhone, *Sci. Rep.* 16:8517, 2026
- Cost: $0 (existing phone)

## Tier 1 — Glasses (TRL 2, this repo)

- SERS nanostar coating on lens
- 785 nm laser diode (eye-safe, <5 mW)
- Photodiode + ADC
- Bluetooth 5.3
- Pupil tracking: IR LED + IR photodiode (separate channel)
- Battery: 8 h continuous
- Target cost: $200–400

## Tier 2 — Toilet mount (TRL 5, Jiang et al. 2026)

- iPRISM silicon photonic chip
- Microfluidic cassette (disposable)
- Detects: UTI + AST (quantitative, 90 min)
- Target cost: $50–100/cassette

## Tier 3 — Lab (TRL 7, existing)

- Full SERS + PCR + sequencing
- STDs, genetics, cancer
- $500+

## ClearSignal is the protocol layer

The ghost signal, pupil gate, and consent badge work identically
across all tiers. The hardware changes. The protocol doesn't.   
