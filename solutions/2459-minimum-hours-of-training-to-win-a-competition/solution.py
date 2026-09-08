class Solution:
    def minNumberOfHours(self, initialEnergy, initialExperience, energy, experience):
        training = 0
        
        # Energy: must always stay strictly greater than total energy needed
        total_energy_needed = sum(energy)
        if initialEnergy <= total_energy_needed:
            training += total_energy_needed - initialEnergy + 1
        
        # Experience: must be strictly greater than each opponent's experience
        # at the time of facing them; simulate and train as needed
        exp = initialExperience
        for e in experience:
            if exp <= e:
                training += e - exp + 1
                exp = e + 1
            exp += e
        
        return training
        
