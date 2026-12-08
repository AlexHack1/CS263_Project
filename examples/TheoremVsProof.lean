

-- A proof that p and q implies p
theorem pq_implies_p (p q : Prop) : p ∧ q → p := by
  intro h
  obtain ⟨hP,hQ⟩ := h
  exact hP

-- A later theorem that USES it.  It only needs the statement, not how it was proved.
theorem rain_of_rain_and_snow (rain snow : Prop) (h : rain ∧ snow) : rain :=
  pq_implies_p rain snow h
