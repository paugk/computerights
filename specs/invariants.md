# Normative invariants

None of these invariants is implemented or tested yet. INV-07 applies only if batch reservations are enabled. The Spanish wording is the original normative text.

- **INV-01** — K, C, H and all quantities are non-negative · *K, C, H y cantidades no negativas*
- **INV-02** — C + H ≤ K · *C+H≤K*
- **INV-03** — Compatible profile · *Perfil compatible*
- **INV-04** — Compatible window · *Ventana compatible*
- **INV-05** — Committed budget cannot be reused · *Presupuesto comprometido no reutilizable*
- **INV-06** — A failure has no economic effect · *Fallo sin efecto económico*
- **INV-07** — Batch is atomic, if enabled · *Batch atómico si habilitado*
- **INV-08** — A receipt is never counted twice · *Recibo no contabilizado dos veces*
- **INV-09** — Consumption ≤ authorized units · *Consumo ≤ unidades autorizadas*
- **INV-10** — Single settlement · *Liquidación única*
- **INV-11** — E = P + R and balance ≥ liabilities · *E=P+R y saldo ≥ pasivos*
- **INV-12** — Authorization is mandatory · *Auth obligatoria*
- **INV-13** — A stale version is rejected · *Versión obsoleta rechazada*
- **INV-14** — Expiry does not extend a right · *Vencimiento no prolonga derecho*
- **INV-15** — A suspended offer accepts no reservations · *Oferta suspendida no reserva*
- **INV-16** — Suspension preserves existing obligations · *Suspensión preserva obligaciones*
- **INV-17** — Signatures are bound to their domain · *Firma vinculada al dominio*
- **INV-18** — Recovery does not duplicate a commitment · *Recuperación no duplica compromiso*
- **INV-19** — The LLM cannot alter policy · *LLM no altera política*
- **INV-20** — Consumed capacity is not released within its window · *Consumo no se libera en ventana*
- **INV-21** — No overlap within the same declared domain · *Sin solapamiento en mismo dominio declarado*
- **INV-22** — An uncertain RPC result requires reconciliation · *RPC incierto obliga a reconciliar*

Notation: K total capacity, C consumed, H held, E escrowed, P paid, R refunded.
