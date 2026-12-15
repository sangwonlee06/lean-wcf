structure Pilot where
  decreed : Prop
  free : Prop
  coerced : Prop

def Core (m : Pilot) : Prop :=
  m.decreed ∧ m.free ∧ ¬ m.coerced

def witness : Pilot := ⟨True, True, False⟩

theorem toySatisfiable : ∃ m : Pilot, Core m := by
  exact ⟨witness, trivial, trivial, fun h => h⟩

theorem conditionalConflict (m : Pilot)
    (h : Core m) (bridge : m.decreed → ¬ m.free) : False :=
  bridge h.1 h.2.1

#print axioms toySatisfiable
#print axioms conditionalConflict
