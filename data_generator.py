import pandas as pd

# --- 1. The Knowledge Tracing Engine (The Brain) ---
class KnowledgeEngine:
    def __init__(self):
        # Initial Mastery Probability (0.3 = 30% sure they know it starting out)
        self.knowledge_state = {} 
        self.params = {'learn': 0.15, 'guess': 0.2, 'slip': 0.1}

    def get_mastery(self, tag):
        return self.knowledge_state.get(tag, 0.3)

    def update(self, tags, is_correct):
        for tag in tags:
            prior = self.get_mastery(tag)
            if is_correct:
                # Formula: P(Known | Correct)
                likelihood = prior * (1 - self.params['slip'])
                marginal = likelihood + (1 - prior) * self.params['guess']
            else:
                # Formula: P(Known | Incorrect)
                likelihood = prior * self.params['slip']
                marginal = likelihood + (1 - prior) * (1 - self.params['guess'])
            
            posterior = likelihood / marginal
            # Add learning probability
            self.knowledge_state[tag] = posterior + (1 - posterior) * self.params['learn']

# --- 2. The Question Bank (The Data Source) ---
# Each question has text, options, correct answer key, and concept tags
question_bank = [
    {
        "id": "Q1",
        "question": "A block slides down a rough incline. Which forces do work?",
        "options": {"A": "Gravity only", "B": "Friction only", "C": "Gravity and Friction", "D": "Normal Force"},
        "correct": "C",
        "tags": ["Work-Energy", "Friction", "Gravity"]
    },
    {
        "id": "Q2",
        "question": "Projectile at max height has velocity:",
        "options": {"A": "Zero", "B": "Horizontal only", "C": "Vertical only", "D": "45 degrees"},
        "correct": "B",
        "tags": ["Kinematics", "Vectors", "Projectile Motion"]
    },
    {
        "id": "Q3",
        "question": "Area under v-t graph represents:",
        "options": {"A": "Acceleration", "B": "Force", "C": "Displacement", "D": "Power"},
        "correct": "C",
        "tags": ["Kinematics", "Graphs"]
    },
    {
        "id": "Q4",
        "question": "Ideally, the work done by Tension in a simple pendulum is:",
        "options": {"A": "Positive", "B": "Negative", "C": "Zero", "D": "Infinite"},
        "correct": "C",
        "tags": ["Work-Energy", "Tension", "Circular Motion"]
    },
    {
        "id": "Q5",
        "question": "A solid sphere and a hollow sphere of same mass and radius roll down an incline. Which reaches bottom first?",
        "options": {"A": "Solid Sphere", "B": "Hollow Sphere", "C": "Both same time", "D": "Depends on angle"},
        "correct": "A",
        "tags": ["Rotational Motion", "Rigid Body Dynamics"]
    },
    {
        "id": "Q6",
        "question": "Electric flux through a cube of side 'a' with charge 'q' at one corner is:",
        "options": {"A": "q/ε₀", "B": "q/4ε₀", "C": "q/8ε₀", "D": "Zero"},
        "correct": "C",
        "tags": ["Electrostatics", "Gauss Law"]
    },
    {
        "id": "Q7",
        "question": "A charged particle enters a magnetic field perpendicular to it. Its Kinetic Energy:",
        "options": {"A": "Increases", "B": "Decreases", "C": "Remains constant", "D": "Becomes zero"},
        "correct": "C",
        "tags": ["Magnetism", "Work-Energy"]
    },
    {
        "id": "Q8",
        "question": "Efficiency of a Carnot engine working between T1 and T2 (T1 > T2) is 50%. If T2 is halved, new efficiency is:",
        "options": {"A": "25%", "B": "50%", "C": "75%", "D": "100%"},
        "correct": "C",
        "tags": ["Thermodynamics", "Heat Engines"]
    },
    {
        "id": "Q9",
        "question": "In Young's Double Slit Experiment, if one slit is covered with glass, the central maxima shifts:",
        "options": {"A": "Towards covered slit", "B": "Away from covered slit", "C": "No shift", "D": "Disappears"},
        "correct": "A",
        "tags": ["Wave Optics", "Interference"]
    },
    {
        "id": "Q10",
        "question": "Time period of a spring-mass system in a lift moving up with acceleration 'g' is:",
        "options": {"A": "2π√(m/g)", "B": "2π√(m/2g)", "C": "2π√(m/k)", "D": "Infinite"},
        "correct": "C",
        "tags": ["SHM", "Oscillations"]
    },
    {
        "id": "Q11",
        "question": "Water flows through a horizontal pipe. At a constriction, finding pressure difference involves:",
        "options": {"A": "Archimedes Principle", "B": "Bernoulli's Principle", "C": "Pascal's Law", "D": "Stokes Law"},
        "correct": "B",
        "tags": ["Fluid Dynamics", "Bernoulli"]
    },
    {
        "id": "Q12",
        "question": "In a series LCR circuit at resonance, the phase difference between voltage and current is:",
        "options": {"A": "π/2", "B": "π", "C": "Zero", "D": "π/4"},
        "correct": "C",
        "tags": ["AC Circuits", "Resonance"]
    },
    {
        "id": "Q13",
        "question": "If momentum of a photon is 'p', its frequency is (h=Planck's const, c=speed of light):",
        "options": {"A": "ph/c", "B": "pc/h", "C": "mh/c", "D": "mc/h"},
        "correct": "B",
        "tags": ["Modern Physics", "Dual Nature"]
    },
    {
        "id": "Q14",
        "question": "Escape velocity from a planet depends on its mass M and radius R as:",
        "options": {"A": "M⁰R⁰", "B": "M¹R⁻¹", "C": "(M/R)¹/²", "D": "(R/M)¹/²"},
        "correct": "C",
        "tags": ["Gravitation", "Escape Velocity"]
    },
    {
        "id": "Q15",
        "question": "Coefficient of restitution 'e' for a perfectly inelastic collision is:",
        "options": {"A": "1", "B": "0", "C": "-1", "D": "0.5"},
        "correct": "B",
        "tags": ["Collision", "Momentum"]
    },
    {
        "id": "Q16",
        "question": "Lenz's Law is a consequence of conservation of:",
        "options": {"A": "Charge", "B": "Momentum", "C": "Energy", "D": "Mass"},
        "correct": "C",
        "tags": ["EMI", "Conservation Laws"]
    },
    {
        "id": "Q17",
        "question": "Doppler effect is applicable to:",
        "options": {"A": "Sound waves only", "B": "Light waves only", "C": "Both Sound and Light", "D": "Neither"},
        "correct": "C",
        "tags": ["Waves", "Doppler Effect"]
    },
    {
        "id": "Q18",
        "question": "Which logic gate is known as the universal gate?",
        "options": {"A": "AND", "B": "OR", "C": "NAND", "D": "XOR"},
        "correct": "C",
        "tags": ["Semiconductors", "Logic Gates"]
    },
    {
        "id": "Q19",
        "question": "Dimensional formula for Viscosity is:",
        "options": {"A": "[ML⁻¹T⁻¹]", "B": "[MLT⁻²]", "C": "[ML²T⁻²]", "D": "[M⁰LT⁻¹]"},
        "correct": "A",
        "tags": ["Units and Dimensions"]
    },
    {
        "id": "Q20",
        "question": "Excess pressure inside a soap bubble is proportional to:",
        "options": {"A": "R", "B": "1/R", "C": "R²", "D": "1/R²"},
        "correct": "B",
        "tags": ["Properties of Matter", "Surface Tension"]
    },
    {
        "id": "Q21",
        "question": "Total Internal Reflection occurs when light moves from:",
        "options": {"A": "Rare to Denser medium", "B": "Denser to Rare medium", "C": "Same medium", "D": "Vacuum to Air"},
        "correct": "B",
        "tags": ["Ray Optics", "TIR"]
    },
    {
        "id": "Q22",
        "question": "In nuclear fission, the binding energy per nucleon of products compared to reactants is:",
        "options": {"A": "Lower", "B": "Higher", "C": "Same", "D": "Zero"},
        "correct": "B",
        "tags": ["Nuclear Physics", "Binding Energy"]
    },
    {
        "id": "Q23",
        "question": "Inserting a dielectric slab between capacitor plates (battery disconnected) causes Potential Diff to:",
        "options": {"A": "Increase", "B": "Decrease", "C": "Remain same", "D": "Become zero"},
        "correct": "B",
        "tags": ["Electrostatics", "Capacitors"]
    },
    {
        "id": "Q24",
        "question": "A person swimming across a river in shortest time must head:",
        "options": {"A": "Perpendicular to flow", "B": "Upstream at angle", "C": "Downstream at angle", "D": "Cannot cross"},
        "correct": "A",
        "tags": ["Kinematics", "Relative Motion"]
    },
    {
        "id": "Q25",
        "question": "Two sound waves of frequencies 256 Hz and 260 Hz produce beats. Beat frequency is:",
        "options": {"A": "2 Hz", "B": "4 Hz", "C": "258 Hz", "D": "516 Hz"},
        "correct": "B",
        "tags": ["Waves", "Beats"]
    },
    {
        "id": "Q26",
        "question": "Minimum deviation in a prism occurs when:",
        "options": {"A": "i = e", "B": "i > e", "C": "i < e", "D": "i = 0"},
        "correct": "A",
        "tags": ["Ray Optics", "Prism"]
    },
    {
        "id": "Q27",
        "question": "In an adiabatic expansion of an ideal gas:",
        "options": {"A": "Temperature increases", "B": "Temperature decreases", "C": "Heat is absorbed", "D": "Heat is released"},
        "correct": "B",
        "tags": ["Thermodynamics", "Adiabatic Process"]
    },
    {
        "id": "Q28",
        "question": "Radius of nth Bohr orbit is proportional to:",
        "options": {"A": "n", "B": "n²", "C": "1/n", "D": "1/n²"},
        "correct": "B",
        "tags": ["Modern Physics", "Bohr Model"]
    },
    {
        "id": "Q29",
        "question": "Electric potential at a point on the equatorial line of a short dipole is:",
        "options": {"A": "kp/r²", "B": "kp/r³", "C": "Zero", "D": "2kp/r²"},
        "correct": "C",
        "tags": ["Electrostatics", "Dipole"]
    },
    {
        "id": "Q30",
        "question": "Magnetic force on a current carrying wire of length L in field B is maximum when angle between L and B is:",
        "options": {"A": "0°", "B": "45°", "C": "90°", "D": "180°"},
        "correct": "C",
        "tags": ["Magnetism", "Lorentz Force"]
    },
    {
        "id": "Q31",
        "question": "Moment of Inertia of a circular disc about its diameter is (Mass M, Radius R):",
        "options": {"A": "MR²/2", "B": "MR²/4", "C": "MR²", "D": "2MR²/5"},
        "correct": "B",
        "tags": ["Rotational Motion", "Moment of Inertia"]
    },
    {
        "id": "Q32",
        "question": "Impedance (Z) of a series LCR circuit is given by:",
        "options": {"A": "R + XL + XC", "B": "√[R² + (XL-XC)²]", "C": "√[R² + (XL+XC)²]", "D": "R"},
        "correct": "B",
        "tags": ["AC Circuits", "Impedance"]
    },
    {
        "id": "Q33",
        "question": "Unit of Self Inductance is:",
        "options": {"A": "Weber", "B": "Tesla", "C": "Henry", "D": "Farad"},
        "correct": "C",
        "tags": ["EMI", "Inductance"]
    },
    {
        "id": "Q34",
        "question": "Capillary rise of water in a tube is due to:",
        "options": {"A": "Viscosity", "B": "Surface Tension", "C": "Gravity", "D": "Buoyancy"},
        "correct": "B",
        "tags": ["Properties of Matter", "Capillarity"]
    },
    {
        "id": "Q35",
        "question": "Which quantity remains constant in Simple Harmonic Motion?",
        "options": {"A": "Kinetic Energy", "B": "Potential Energy", "C": "Total Mechanical Energy", "D": "Acceleration"},
        "correct": "C",
        "tags": ["SHM", "Energy Conservation"]
    },
    {
        "id": "Q36",
        "question": "Orbital velocity of a satellite very close to Earth surface is approx:",
        "options": {"A": "11.2 km/s", "B": "8 km/s", "C": "3 km/s", "D": "25 km/s"},
        "correct": "B",
        "tags": ["Gravitation", "Satellite Motion"]
    },
    {
        "id": "Q37",
        "question": "To increase magnifying power of an astronomical telescope, which focal length (f) adjustments are needed?",
        "options": {"A": "Increase fo, Increase fe", "B": "Increase fo, Decrease fe", "C": "Decrease fo, Increase fe", "D": "Decrease fo, Decrease fe"},
        "correct": "B",
        "tags": ["Ray Optics", "Optical Instruments"]
    },
    {
        "id": "Q38",
        "question": "Output of a NOR gate is High (1) only when inputs are:",
        "options": {"A": "0, 0", "B": "0, 1", "C": "1, 0", "D": "1, 1"},
        "correct": "A",
        "tags": ["Semiconductors", "Logic Gates"]
    },
    {
        "id": "Q39",
        "question": "Dimensions of Planck's constant are same as:",
        "options": {"A": "Energy", "B": "Momentum", "C": "Angular Momentum", "D": "Power"},
        "correct": "C",
        "tags": ["Units and Dimensions", "Physical Quantities"]
    },
    {
        "id": "Q40",
        "question": "Kirchhoff's Junction Law is based on conservation of:",
        "options": {"A": "Energy", "B": "Charge", "C": "Momentum", "D": "Mass"},
        "correct": "B",
        "tags": ["Current Electricity", "Kirchhoff Laws"]
    },
    {
        "id": "Q41",
        "question": "De Broglie wavelength of a particle moving with velocity v is:",
        "options": {"A": "h/mv", "B": "mv/h", "C": "hmv", "D": "h/v"},
        "correct": "A",
        "tags": ["Dual Nature", "Matter Waves"]
    },
    {
        "id": "Q42",
        "question": "Value of Rydberg constant R is approximately:",
        "options": {"A": "1.097 x 10⁷ m⁻¹", "B": "6.63 x 10⁻³⁴ Js", "C": "3 x 10⁸ m/s", "D": "9 x 10⁹ Nm²/C²"},
        "correct": "A",
        "tags": ["Atoms", "Spectroscopy"]
    },
    {
        "id": "Q43",
        "question": "Root Mean Square (RMS) speed of gas molecules is proportional to:",
        "options": {"A": "T", "B": "√T", "C": "T²", "D": "1/T"},
        "correct": "B",
        "tags": ["Kinetic Theory", "Ideal Gas"]
    },
    {
        "id": "Q44",
        "question": "In Amplitude Modulation, if modulation index > 1, it results in:",
        "options": {"A": "No distortion", "B": "Distortion/Overmodulation", "C": "Amplification", "D": "Attenuation"},
        "correct": "B",
        "tags": ["Communication Systems", "Modulation"]
    }
]

# --- 3. The Interactive Test (The User Interface) ---
# --- 3. The Interactive Test (The User Interface) ---
def run_test(engine=None):
    if engine is None:
        engine = KnowledgeEngine()
    
    labeled_data = []

    print("\n--- JEE PHYSICS DIAGNOSTIC TEST ---")
    print("Type A, B, C, or D for your answer.\n")

    for q in question_bank:
        print(f"[{q['id']}] {q['question']}")
        for key, val in q['options'].items():
            print(f"   {key}) {val}")
        
        # Get user input
        user_ans = input("Your Answer: ").strip().upper()
        
        # Check correctness
        is_correct = (user_ans == q['correct'])
        correctness_text = "Correct" if is_correct else "Incorrect"
        
        # Log data for the user to see
        print(f"-> Result: {correctness_text}")
        if not is_correct:
            print(f"   (Correct was {q['correct']})")
        print("-" * 40)

        # FEED THE AI: Update the Knowledge Engine immediately
        engine.update(q['tags'], is_correct)

        # Create a record for this question attempt
        # Copy the question data and add the result
        record = q.copy()
        record['result'] = 1 if is_correct else 0
        labeled_data.append(record)

    return labeled_data, engine

# --- 4. The Report Generator ---
def generate_report(engine):
    print("\n" + "="*30)
    print("PERFORMANCE ANALYSIS")
    print("="*30)
    
    data = []
    for tag, score in engine.knowledge_state.items():
        # Classify based on probability score
        if score >= 0.75:
            status = "STRONG"
        elif score >= 0.45:
            status = "AVERAGE"
        else:
            status = "WEAK"
        
        data.append({"Topic": tag, "Mastery Score": f"{score:.0%}", "Status": status})

    # Sort: Weakest topics first (so student sees what to fix)
    df = pd.DataFrame(data).sort_values(by="Mastery Score", ascending=True)
    print(df.to_string(index=False))

# --- Run the Program ---
if __name__ == "__main__":
    # Initialize engine
    my_engine = KnowledgeEngine()
    
    # Run test and capture data
    student_results, trained_engine = run_test(my_engine)
    
    # Generate report
    generate_report(trained_engine)
    
    # Optional: Print captured data summary
    print("\n[DEBUG] Data collected:", len(student_results), "items")
    print([i for i in student_results])