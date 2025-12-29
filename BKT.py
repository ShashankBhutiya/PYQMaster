#bayesian Knolege tracing 
import pandas as pd

class BayesianKnowledgeTracer:
    def __init__(self, initial_p=0.3, learn_rate=0.15, guess_rate=0.2, slip_rate=0.1):
        """
        initial_p: Prior probability the student knows a concept before any questions.
        learn_rate: Probability student learns the concept after an interaction.
        guess_rate: Probability student guesses correctly without knowing.
        slip_rate: Probability student makes a mistake despite knowing.
        """
        self.params = {
            'learn': learn_rate,
            'guess': guess_rate,
            'slip': slip_rate
        }
        # Stores current probability of mastery for each tag: { 'Friction': 0.45, ... }
        self.knowledge_state = {}
        self.default_mastery = initial_p

    def get_mastery(self, tag):
        return self.knowledge_state.get(tag, self.default_mastery)

    def update_concept(self, tag, is_correct):
        """Updates the mastery probability for a single tag based on BKT formula."""
        prior = self.get_mastery(tag)
        
        # 1. Calculate Posterior Probability based on evidence (Correct/Incorrect)
        if is_correct:
            # P(L|Correct) = (P(L) * (1-Slip)) / (P(L)*(1-Slip) + (1-P(L))*Guess)
            likelihood = prior * (1 - self.params['slip'])
            marginal = likelihood + (1 - prior) * self.params['guess']
        else:
            # P(L|Incorrect) = (P(L) * Slip) / (P(L)*Slip + (1-P(L))*(1-Guess))
            likelihood = prior * self.params['slip']
            marginal = likelihood + (1 - prior) * (1 - self.params['guess'])
            
        posterior = likelihood / marginal

        # 2. Account for Learning (Transition from Unlearned to Learned state)
        # P(L_next) = P(L_posterior) + (1 - P(L_posterior)) * P(Learn)
        new_mastery = posterior + (1 - posterior) * self.params['learn']
        
        self.knowledge_state[tag] = new_mastery

    def process_question(self, tags, is_correct):
        """Updates all tags associated with a single question."""
        for tag in tags:
            self.update_concept(tag, is_correct)

# --- Simulation Data ---
# 1 = Correct, 0 = Incorrect
# questions = {'id': 'Q1', 'question': 'A block slides down a rough incline. Which forces do work?', 'options': {'A': 'Gravity only', 'B': 'Friction only', 'C': 'Gravity and Friction', 'D': 'Normal Force'}, 'correct': 'C', 'tags': ['Work-Energy', 'Friction', 'Gravity'], 'result': 0}, {'id': 'Q2', 'question': 'Projectile at max height has velocity:', 'options': {'A': 'Zero', 'B': 'Horizontal only', 'C': 'Vertical only', 'D': '45 degrees'}, 'correct': 'B', 'tags': ['Kinematics', 'Vectors', 'Projectile Motion'], 'result': 1}, {'id': 'Q3', 'question': 'Area under v-t graph represents:', 'options': {'A': 'Acceleration', 'B': 'Force', 'C': 'Displacement', 'D': 'Power'}, 'correct': 'C', 'tags': ['Kinematics', 'Graphs'], 'result': 0}, {'id': 'Q4', 'question': 'Ideally, the work done by Tension in a simple pendulum is:', 'options': {'A': 'Positive', 'B': 'Negative', 'C': 'Zero', 'D': 'Infinite'}, 'correct': 'C', 'tags': ['Work-Energy', 'Tension', 'Circular Motion'], 'result': 0}, {'id': 'Q5', 'question': 'A solid sphere and a hollow sphere of same mass and radius roll down an incline. Which reaches bottom first?', 'options': {'A': 'Solid Sphere', 'B': 'Hollow Sphere', 'C': 'Both same time', 'D': 'Depends on angle'}, 'correct': 'A', 'tags': ['Rotational Motion', 'Rigid Body Dynamics'], 'result': 0}, {'id': 'Q6', 'question': "Electric flux through a cube of side 'a' with charge 'q' at one corner is:", 'options': {'A': 'q/ε₀', 'B': 'q/4ε₀', 'C': 'q/8ε₀', 'D': 'Zero'}, 'correct': 'C', 'tags': ['Electrostatics', 'Gauss Law'], 'result': 0}, {'id': 'Q7', 'question': 'A charged particle enters a magnetic field perpendicular to it. Its Kinetic Energy:', 'options': {'A': 'Increases', 'B': 'Decreases', 'C': 'Remains constant', 'D': 'Becomes zero'}, 'correct': 'C', 'tags': ['Magnetism', 'Work-Energy'], 'result': 0}, {'id': 'Q8', 'question': 'Efficiency of a Carnot engine working between T1 and T2 (T1 > T2) is 50%. If T2 is halved, new efficiency is:', 'options': {'A': '25%', 'B': '50%', 'C': '75%', 'D': '100%'}, 'correct': 'C', 'tags': ['Thermodynamics', 'Heat Engines'], 'result': 0}, {'id': 'Q9', 'question': "In Young's Double Slit Experiment, if one slit is covered with glass, the central maxima shifts:", 'options': {'A': 'Towards covered slit', 'B': 'Away from covered slit', 'C': 'No shift', 'D': 'Disappears'}, 'correct': 'A', 'tags': ['Wave Optics', 'Interference'], 'result': 0}, {'id': 'Q10', 'question': "Time period of a spring-mass system in a lift moving up with acceleration 'g' is:", 'options': {'A': '2π√(m/g)', 'B': '2π√(m/2g)', 'C': '2π√(m/k)', 'D': 'Infinite'}, 'correct': 'C', 'tags': ['SHM', 'Oscillations'], 'result': 0}, {'id': 'Q11', 'question': 'Water flows through a horizontal pipe. At a constriction, finding pressure difference involves:', 'options': {'A': 'Archimedes Principle', 'B': "Bernoulli's Principle", 'C': "Pascal's Law", 'D': 'Stokes Law'}, 'correct': 'B', 'tags': ['Fluid Dynamics', 'Bernoulli'], 'result': 1}, {'id': 'Q12', 'question': 'In a series LCR circuit at resonance, the phase difference between voltage and current is:', 'options': {'A': 'π/2', 'B': 'π', 'C': 'Zero', 'D': 'π/4'}, 'correct': 'C', 'tags': ['AC Circuits', 'Resonance'], 'result': 0}, {'id': 'Q13', 'question': "If momentum of a photon is 'p', its frequency is (h=Planck's const, c=speed of light):", 'options': {'A': 'ph/c', 'B': 'pc/h', 'C': 'mh/c', 'D': 'mc/h'}, 'correct': 'B', 'tags': ['Modern Physics', 'Dual Nature'], 'result': 1}, {'id': 'Q14', 'question': 'Escape velocity from a planet depends on its mass M and radius R as:', 'options': {'A': 'M⁰R⁰', 'B': 'M¹R⁻¹', 'C': '(M/R)¹/²', 'D': '(R/M)¹/²'}, 'correct': 'C', 'tags': ['Gravitation', 'Escape Velocity'], 'result': 0}, {'id': 'Q15', 'question': "Coefficient of restitution 'e' for a perfectly inelastic collision is:", 'options': {'A': '1', 'B': '0', 'C': '-1', 'D': '0.5'}, 'correct': 'B', 'tags': ['Collision', 'Momentum'], 'result': 1}, {'id': 'Q16', 'question': "Lenz's Law is a consequence of conservation of:", 'options': {'A': 'Charge', 'B': 'Momentum', 'C': 'Energy', 'D': 'Mass'}, 'correct': 'C', 'tags': ['EMI', 'Conservation Laws'], 'result': 0}, {'id': 'Q17', 'question': 'Doppler effect is applicable to:', 'options': {'A': 'Sound waves only', 'B': 'Light waves only', 'C': 'Both Sound and Light', 'D': 'Neither'}, 'correct': 'C', 'tags': ['Waves', 'Doppler Effect'], 'result': 0}, {'id': 'Q18', 'question': 'Which logic gate is known as the universal gate?', 'options': {'A': 'AND', 'B': 'OR', 'C': 'NAND', 'D': 'XOR'}, 'correct': 'C', 'tags': ['Semiconductors', 'Logic Gates'], 'result': 0}, {'id': 'Q19', 'question': 'Dimensional formula for Viscosity is:', 'options': {'A': '[ML⁻¹T⁻¹]', 'B': '[MLT⁻²]', 'C': '[ML²T⁻²]', 'D': '[M⁰LT⁻¹]'}, 'correct': 'A', 'tags': ['Units and Dimensions'], 'result': 0}, {'id': 'Q20', 'question': 'Excess pressure inside a soap bubble is proportional to:', 'options': {'A': 'R', 'B': '1/R', 'C': 'R²', 'D': '1/R²'}, 'correct': 'B', 'tags': ['Properties of Matter', 'Surface Tension'], 'result': 1}, {'id': 'Q21', 'question': 'Total Internal Reflection occurs when light moves from:', 'options': {'A': 'Rare to Denser medium', 'B': 'Denser to Rare medium', 'C': 'Same medium', 'D': 'Vacuum to Air'}, 'correct': 'B', 'tags': ['Ray Optics', 'TIR'], 'result': 1}, {'id': 'Q22', 'question': 'In nuclear fission, the binding energy per nucleon of products compared to reactants is:', 'options': {'A': 'Lower', 'B': 'Higher', 'C': 'Same', 'D': 'Zero'}, 'correct': 'B', 'tags': ['Nuclear Physics', 'Binding Energy'], 'result': 1}, {'id': 'Q23', 'question': 'Inserting a dielectric slab between capacitor plates (battery disconnected) causes Potential Diff to:', 'options': {'A': 'Increase', 'B': 'Decrease', 'C': 'Remain same', 'D': 'Become zero'}, 'correct': 'B', 'tags': ['Electrostatics', 'Capacitors'], 'result': 1}, {'id': 'Q24', 'question': 'A person swimming across a river in shortest time must head:', 'options': {'A': 'Perpendicular to flow', 'B': 'Upstream at angle', 'C': 'Downstream at angle', 'D': 'Cannot cross'}, 'correct': 'A', 'tags': ['Kinematics', 'Relative Motion'], 'result': 0}, {'id': 'Q25', 'question': 'Two sound waves of frequencies 256 Hz and 260 Hz produce beats. Beat frequency is:', 'options': {'A': '2 Hz', 'B': '4 Hz', 'C': '258 Hz', 'D': '516 Hz'}, 'correct': 'B', 'tags': ['Waves', 'Beats'], 'result': 1}, {'id': 'Q26', 'question': 'Minimum deviation in a prism occurs when:', 'options': {'A': 'i = e', 'B': 'i > e', 'C': 'i < e', 'D': 'i = 0'}, 'correct': 'A', 'tags': ['Ray Optics', 'Prism'], 'result': 0}, {'id': 'Q27', 'question': 'In an adiabatic expansion of an ideal gas:', 'options': {'A': 'Temperature increases', 'B': 'Temperature decreases', 'C': 'Heat is absorbed', 'D': 'Heat is released'}, 'correct': 'B', 'tags': ['Thermodynamics', 'Adiabatic Process'], 'result': 1}, {'id': 'Q28', 'question': 'Radius of nth Bohr orbit is proportional to:', 'options': {'A': 'n', 'B': 'n²', 'C': '1/n', 'D': '1/n²'}, 'correct': 'B', 'tags': ['Modern Physics', 'Bohr Model'], 'result': 1}, {'id': 'Q29', 'question': 'Electric potential at a point on the equatorial line of a short dipole is:', 'options': {'A': 'kp/r²', 'B': 'kp/r³', 'C': 'Zero', 'D': '2kp/r²'}, 'correct': 'C', 'tags': ['Electrostatics', 'Dipole'], 'result': 0}, {'id': 'Q30', 'question': 'Magnetic force on a current carrying wire of length L in field B is maximum when angle between L and B is:', 'options': {'A': '0°', 'B': '45°', 'C': '90°', 'D': '180°'}, 'correct': 'C', 'tags': ['Magnetism', 'Lorentz Force'], 'result': 0}, {'id': 'Q31', 'question': 'Moment of Inertia of a circular disc about its diameter is (Mass M, Radius R):', 'options': {'A': 'MR²/2', 'B': 'MR²/4', 'C': 'MR²', 'D': '2MR²/5'}, 'correct': 'B', 'tags': ['Rotational Motion', 'Moment of Inertia'], 'result': 1}, {'id': 'Q32', 'question': 'Impedance (Z) of a series LCR circuit is given by:', 'options': {'A': 'R + XL + XC', 'B': '√[R² + (XL-XC)²]', 'C': '√[R² + (XL+XC)²]', 'D': 'R'}, 'correct': 'B', 'tags': ['AC Circuits', 'Impedance'], 'result': 1}, {'id': 'Q33', 'question': 'Unit of Self Inductance is:', 'options': {'A': 'Weber', 'B': 'Tesla', 'C': 'Henry', 'D': 'Farad'}, 'correct': 'C', 'tags': ['EMI', 'Inductance'], 'result': 0}, {'id': 'Q34', 'question': 'Capillary rise of water in a tube is due to:', 'options': {'A': 'Viscosity', 'B': 'Surface Tension', 'C': 'Gravity', 'D': 'Buoyancy'}, 'correct': 'B', 'tags': ['Properties of Matter', 'Capillarity'], 'result': 1}, {'id': 'Q35', 'question': 'Which quantity remains constant in Simple Harmonic Motion?', 'options': {'A': 'Kinetic Energy', 'B': 'Potential Energy', 'C': 'Total Mechanical Energy', 'D': 'Acceleration'}, 'correct': 'C', 'tags': ['SHM', 'Energy Conservation'], 'result': 0}, {'id': 'Q36', 'question': 'Orbital velocity of a satellite very close to Earth surface is approx:', 'options': {'A': '11.2 km/s', 'B': '8 km/s', 'C': '3 km/s', 'D': '25 km/s'}, 'correct': 'B', 'tags': ['Gravitation', 'Satellite Motion'], 'result': 1}, {'id': 'Q37', 'question': 'To increase magnifying power of an astronomical telescope, which focal length (f) adjustments are needed?', 'options': {'A': 'Increase fo, Increase fe', 'B': 'Increase fo, Decrease fe', 'C': 'Decrease fo, Increase fe', 'D': 'Decrease fo, Decrease fe'}, 'correct': 'B', 'tags': ['Ray Optics', 'Optical Instruments'], 'result': 1}, {'id': 'Q38', 'question': 'Output of a NOR gate is High (1) only when inputs are:', 'options': {'A': '0, 0', 'B': '0, 1', 'C': '1, 0', 'D': '1, 1'}, 'correct': 'A', 'tags': ['Semiconductors', 'Logic Gates'], 'result': 0}, {'id': 'Q39', 'question': "Dimensions of Planck's constant are same as:", 'options': {'A': 'Energy', 'B': 'Momentum', 'C': 'Angular Momentum', 'D': 'Power'}, 'correct': 'C', 'tags': ['Units and Dimensions', 'Physical Quantities'], 'result': 0}, {'id': 'Q40', 'question': "Kirchhoff's Junction Law is based on conservation of:", 'options': {'A': 'Energy', 'B': 'Charge', 'C': 'Momentum', 'D': 'Mass'}, 'correct': 'B', 'tags': ['Current Electricity', 'Kirchhoff Laws'], 'result': 1}, {'id': 'Q41', 'question': 'De Broglie wavelength of a particle moving with velocity v is:', 'options': {'A': 'h/mv', 'B': 'mv/h', 'C': 'hmv', 'D': 'h/v'}, 'correct': 'A', 'tags': ['Dual Nature', 'Matter Waves'], 'result': 0}, {'id': 'Q42', 'question': 'Value of Rydberg constant R is approximately:', 'options': {'A': '1.097 x 10⁷ m⁻¹', 'B': '6.63 x 10⁻³⁴ Js', 'C': '3 x 10⁸ m/s', 'D': '9 x 10⁹ Nm²/C²'}, 'correct': 'A', 'tags': ['Atoms', 'Spectroscopy'], 'result': 0}, {'id': 'Q43', 'question': 'Root Mean Square (RMS) speed of gas molecules is proportional to:', 'options': {'A': 'T', 'B': '√T', 'C': 'T²', 'D': '1/T'}, 'correct': 'B', 'tags': ['Kinetic Theory', 'Ideal Gas'], 'result': 1}, {'id': 'Q44', 'question': 'In Amplitude Modulation, if modulation index > 1, it results in:', 'options': {'A': 'No distortion', 'B': 'Distortion/Overmodulation', 'C': 'Amplification', 'D': 'Attenuation'}, 'correct': 'B', 'tags': ['Communication Systems', 'Modulation'], 'result': 1}
questions = question_bank = [
    {
        "id": "Q1",
        "question": "A light wave is propagating with plane wave fronts of the type x + y + z = constant. The angle made by the direction of wave propagation with the x-axis is :",
        "options": {
            "A": "cos⁻¹(1/√3)",
            "B": "cos⁻¹(2/3)",
            "C": "cos⁻¹(1/3)",
            "D": "cos⁻¹(√2/3)"
        },
        "correct": "A",
        "tags": ["Optics", "Wave Motion", "Vectors"]
    },
    {
        "id": "Q2",
        "question": "The equation for real gas is given by (P + a/V²)(V - b) = RT, where P, V, T and R are the pressure, volume, temperature and gas constant, respectively. The dimension of ab⁻² is equivalent to that of :",
        "options": {
            "A": "Planck's constant",
            "B": "Compressibility",
            "C": "Strain",
            "D": "Energy density"
        },
        "correct": "B",
        "tags": ["Units and Dimensions", "Thermodynamics", "Dimensional Analysis"]
    },
    {
        "id": "Q3",
        "question": "A cord of negligible mass is wound around the rim of a wheel supported by spokes with negligible mass. The mass of wheel is 10 kg and radius is 10 cm and it can freely rotate without any friction. Initially the wheel is at rest. If a steady pull of 20 N is applied on the cord, the angular velocity of the wheel, after the cord is unwound by 1 m, would be :",
        "options": {
            "A": "20 rad/s",
            "B": "30 rad/s",
            "C": "10 rad/s",
            "D": "0 rad/s"
        },
        "correct": "A",
        "tags": ["Rotational Motion", "Torque", "Kinematics"]
    },
    {
        "id": "Q4",
        "question": "A slanted object AB is placed on one side of convex lens as shown in the diagram. The image is formed on the opposite side. Angle made by the image with principal axis is : (Given: Object coordinates A(30cm, 0) and B(30cm, 1cm) effectively, but diagram shows slant. Focal length f = 20 cm)",
        "options": {
            "A": "-α/2",
            "B": "-45°",
            "C": "+45°",
            "D": "-α"
        },
        "correct": "B",
        "tags": ["Optics", "Lenses", "Ray Optics"]
    },
    {
        "id": "Q5",
        "question": "Consider two infinitely large plane parallel conducting plates as shown below. The plates are uniformly charged with a surface charge density +σ and -2σ. The force experienced by a point charge +q placed at the mid point between two plates will be:",
        "options": {
            "A": "σq / (4ε₀)",
            "B": "3σq / (2ε₀)",
            "C": "3σq / (4ε₀)",
            "D": "σq / (2ε₀)"
        },
        "correct": "B",
        "tags": ["Electrostatics", "Electric Field", "Capacitors"]
    },
    {
        "id": "Q6",
        "question": "A river is flowing from west to east direction with speed of 9 km/h. If a boat capable of moving at a maximum speed of 27 km/h in still water, crosses the river in half a minute, while moving with maximum speed at an angle of 150° to direction of river flow, then the width of the river is :",
        "options": {
            "A": "300 m",
            "B": "112.5 m",
            "C": "75 m",
            "D": "112.5 × √3 m"
        },
        "correct": "B",
        "tags": ["Kinematics", "Relative Velocity", "Vectors"]
    },
    {
        "id": "Q7",
        "question": "A point charge +q is placed at the origin. A second point charge +9q is placed at (d, 0, 0) in Cartesian coordinate system. The point in between them where the electric field vanishes is :",
        "options": {
            "A": "(4d/3, 0, 0)",
            "B": "(d/4, 0, 0)",
            "C": "(3d/4, 0, 0)",
            "D": "(d/3, 0, 0)"
        },
        "correct": "B",
        "tags": ["Electrostatics", "Electric Field", "Point Charges"]
    },
    {
        "id": "Q8",
        "question": "The battery of a mobile phone is rated as 4.2 V, 5800 mAh. How much energy is stored in it when fully charged?",
        "options": {
            "A": "43.8 kJ",
            "B": "48.7 kJ",
            "C": "87.7 kJ",
            "D": "24.4 kJ"
        },
        "correct": "C",
        "tags": ["Current Electricity", "Energy", "Power"]
    },
    {
        "id": "Q9",
        "question": "A particle is subjected two simple harmonic motions as: x₁ = √7 sin(5t) cm and x₂ = 2√7 sin(5t + π/3) cm where x is displacement and t is time in seconds. The maximum acceleration of the particle is x × 10⁻² ms⁻². The value of x is :",
        "options": {
            "A": "175",
            "B": "25√7",
            "C": "5√7",
            "D": "125"
        },
        "correct": "A",
        "tags": ["Simple Harmonic Motion", "Oscillations", "Waves"]
    },
    {
        "id": "Q10",
        "question": "The relationship between the magnetic susceptibility (χ) and the magnetic permeability (μ) is given by : (μ₀ is the permeability of free space and μᵣ is relative permeability)",
        "options": {
            "A": "χ = (μ/μ₀) - 1",
            "B": "χ = (μ/μ₀) + 1",
            "C": "χ = μᵣ + 1",
            "D": "χ = 1 - (μ/μ₀)"
        },
        "correct": "A",
        "tags": ["Magnetism", "Magnetic Properties of Matter"]
    },
    {
        "id": "Q11",
        "question": "A zener diode with 5V zener voltage is used to regulate an unregulated dc voltage input of 25 V. For a 400Ω resistor connected in series, the zener current is found to be 4 times load current. The load current (I_L) and load resistance (R_L) are :",
        "options": {
            "A": "I_L = 20 mA; R_L = 250Ω",
            "B": "I_L = 10 A; R_L = 0.5Ω",
            "C": "I_L = 0.02 mA; R_L = 250Ω",
            "D": "I_L = 10 mA; R_L = 500Ω"
        },
        "correct": "D",
        "tags": ["Semiconductors", "Zener Diode", "Electronics"]
    },
    {
        "id": "Q12",
        "question": "In an adiabatic process, which of the following statements is true?",
        "options": {
            "A": "The molar heat capacity is infinite",
            "B": "Work done by the gas equals the increase in internal energy",
            "C": "The molar heat capacity is zero",
            "D": "The internal energy of the gas decreases as the temperature increases"
        },
        "correct": "C",
        "tags": ["Thermodynamics", "Adiabatic Process"]
    },
    {
        "id": "Q13",
        "question": "A square Lamina OABC of length 10 cm is pivoted at 'O'. Forces act at Lamina as shown in figure. If Lamina remains stationary, then the magnitude of F is : (Forces: 10N at B in y-dir, 10N at C in x-dir, 10N at A in -y dir, F at C in -x dir)",
        "options": {
            "A": "20 N",
            "B": "0 (zero)",
            "C": "10 N",
            "D": "10√2 N"
        },
        "correct": "C",
        "tags": ["Rotational Motion", "Torque", "Equilibrium"]
    },
    {
        "id": "Q14",
        "question": "Let B₁ be the magnitude of magnetic field at center of a circular coil of radius R carrying current I. Let B₂ be the magnitude of magnetic field at an axial distance 'x' from the center. For x : R = 3 : 4, B₂/B₁ is :",
        "options": {
            "A": "4 : 5",
            "B": "16 : 25",
            "C": "64 : 125",
            "D": "25 : 16"
        },
        "correct": "C",
        "tags": ["Magnetism", "Magnetic Field", "Current Loop"]
    },
    {
        "id": "Q15",
        "question": "Considering Bohr's atomic model for hydrogen atom :",
        "options": {
            "A": "the energy of H atom in ground state is same as energy of He⁺ ion in its first excited state.",
            "B": "the energy of H atom in ground state is same as that for Li⁺⁺ ion in its second excited state.",
            "C": "the energy of H atom in its ground state is same as that of He⁺ ion for its ground state.",
            "D": "the energy of He⁺ ion in its first excited state is same as that for Li⁺⁺ ion in its ground state"
        },
        "correct": "A",
        "tags": ["Modern Physics", "Bohr Model", "Atomic Structure"]
    },
    {
        "id": "Q16",
        "question": "Moment of inertia of a rod of mass 'M' and length 'L' about an axis passing through its center and normal to its length is 'α'. Now the rod is cut into two equal parts and these parts are joined symmetrically to form a cross shape. Moment of inertia of cross about an axis passing through its center and normal to plane containing cross is :",
        "options": {
            "A": "α",
            "B": "α/4",
            "C": "α/8",
            "D": "α/2"
        },
        "correct": "D",
        "tags": ["Rotational Motion", "Moment of Inertia"]
    },
    {
        "id": "Q17",
        "question": "A spherical surface separates two media of refractive indices 1 and 1.5 as shown in figure. Distance of the image of an object 'O', is : (C is the center of curvature of the spherical surface and R is the radius of curvature) (Given R=0.4m, Distance of O = 0.2m)",
        "options": {
            "A": "0.24 m right to the spherical surface",
            "B": "0.4 m left to the spherical surface",
            "C": "0.24 m left to the spherical surface",
            "D": "0.4 m right to the spherical surface"
        },
        "correct": "D",
        "tags": ["Optics", "Refraction", "Spherical Surface"]
    },
    {
        "id": "Q18",
        "question": "Match List-I with List-II.\nList-I\n(A) Coefficient of viscosity\n(B) Intensity of wave\n(C) Pressure gradient\n(D) Compressibility\n\nList-II\n(I) [ML⁰T⁻³]\n(II) [ML⁻²T⁻²]\n(III) [M⁻¹LT²]\n(IV) [ML⁻¹T⁻¹]\n\nChoose the correct answer from the options given below :",
        "options": {
            "A": "(A)-(I), (B)-(IV), (C)-(III), (D)-(II)",
            "B": "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)",
            "C": "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)",
            "D": "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)"
        },
        "correct": "B",
        "tags": ["Units and Dimensions", "Dimensional Formula"]
    },
    {
        "id": "Q19",
        "question": "A small bob of mass 100 mg and charge +10 μC is connected to an insulating string of length 1 m. It is brought near to an infinitely long nonconducting sheet of charge density 'σ' as shown in figure. If string subtends an angle of 45° with the sheet at equilibrium the charge density of sheet will be : (Given, ε₀ = 8.85 × 10⁻¹² F/m and acceleration due to gravity, g = 10 m/s²)",
        "options": {
            "A": "0.885 nC/m²",
            "B": "17.7 nC/m²",
            "C": "885 nC/m²",
            "D": "1.77 nC/m²"
        },
        "correct": "A",
        "tags": ["Electrostatics", "Electric Field", "Equilibrium"]
    },
    {
        "id": "Q20",
        "question": "A monochromatic light is incident on a metallic plate having work function φ. An electron, emitted normally to the plate from a point A with maximum kinetic energy, enters a constant magnetic field, perpendicular to the initial velocity of electron. The electron passes through a curve and hits back the plate at a point B. The distance between A and B is : (Given : The magnitude of charge of an electron is e and mass is m, h is Planck's constant and c is velocity of light. Take the magnetic field exists throughout the path of electron)",
        "options": {
            "A": "√[2m((hc/λ) - φ)] / eB",
            "B": "√[m((hc/λ) - φ)] / eB",
            "C": "√[8m((hc/λ) - φ)] / eB",
            "D": "2√[m((hc/λ) - φ)] / eB"
        },
        "correct": "D",
        "tags": ["Modern Physics", "Photoelectric Effect", "Magnetic Field"]
    }
]
# --- Run the Tracer ---
if __name__ == "__main__":
    tracer = BayesianKnowledgeTracer()

    print(f"{'Question':<30} | {'Result':<10} | {'Updated Tags'}")
    print("-" * 70)

    for q in questions:
        tracer.process_question(q['tags'], q['result'] == 1)
        status = "Correct" if q['result'] == 1 else "Incorrect"
        print(f"{q['question']:<30} | {status:<10} | {', '.join(q['tags'])}")

    # --- Final Analysis ---
    print("\n" + "="*30)
    print("FINAL STUDENT REPORT")
    print("="*30)

    report_data = []
    for tag, score in tracer.knowledge_state.items():
        classification = "Strong" if score > 0.7 else ("Weak" if score < 0.4 else "Moderate")
        report_data.append({"Topic": tag, "Mastery %": round(score * 100, 1), "Status": classification})

    # Display as DataFrame
    df_report = pd.DataFrame(report_data).sort_values(by="Mastery %", ascending=False)
    print(df_report.to_string(index=False))