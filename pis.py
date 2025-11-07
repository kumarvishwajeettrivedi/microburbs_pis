import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class propertyInvetiblityScore:
    def __init__(self):
        self.pillars = {
            'Growth & Demand': 0.4,
            'Yield & Cash Flow': 0.3, 
            'Risk & Resilience': 0.3
        }
        
        self.metrics = {
            'Growth & Demand': {
                'Population Growth': 0.3,
                'Infrastructure Pipeline': 0.3,
                'Employment Diversity': 0.2,
                'Financial Stress Index': 0.2
            },
            'Yield & Cash Flow': {
                'Rental Yield': 0.4,
                'Vacancy Rate': 0.3,
                'Days on Market': 0.3
            },
            'Risk & Resilience': {
                'Climate Risk': 0.4,
                'Insurance Affordability': 0.3,
                'Transaction Liquidity': 0.3
            }
        }
    
    def calculatePillarScore(self, pillar_data):
        #calculating pillar score
        total_score = 0
        for metric, weight in self.metrics[pillar_data['name']].items():
            total_score += pillar_data[metric] * weight
        return min(10, max(0, total_score))
    
    def finalScoreCalculation(self, suburb_data):
        #Pis grade
        pillar_scores = {}
        
        for pillar, weight in self.pillars.items():
            pillar_data = {
                'name': pillar,
                **suburb_data[pillar]
            }
            pillar_scores[pillar] = self.calculatePillarScore(pillar_data)
        
        final_score = sum(pillar_scores[p] * weight for p, weight in self.pillars.items())
        
        return {
            'final_score': final_score,
            'pillar_scores': pillar_scores,
            'grade': self.getGrade(final_score)
        }
    
    def getGrade(self, score):
        #socre to letter
        if score >= 8.5: return 'A'
        elif score >= 7.0: return 'B' 
        elif score >= 5.5: return 'C'
        elif score >= 4.0: return 'D'
        else: return 'F'
    
    def visualizeScore(self, suburb_name, results):
        #chart visualization fun
        pillars = list(self.pillars.keys())
        scores = [results['pillar_scores'][p] for p in pillars]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        angles = np.linspace(0, 2*np.pi, len(pillars), endpoint=False).tolist()
        scores += scores[:1]
        angles += angles[:1]
        
        ax1.plot(angles, scores, 'o-', linewidth=2)
        ax1.fill(angles, scores, alpha=0.25)
        ax1.set_xticks(angles[:-1])
        ax1.set_xticklabels(pillars)
        ax1.set_ylim(0, 10)
        ax1.set_title(f'{suburb_name} - Pillar Scores')
        
        colors = {'A': 'green', 'B': 'blue', 'C': 'orange', 'D': 'yellow', 'F': 'red'}
        ax2.text(0.5, 0.5, f"Final Grade: {results['grade']}\nScore: {results['final_score']:.1f}/10", 
                fontsize=20, ha='center', va='center', 
                bbox=dict(boxstyle="round,pad=0.3", facecolor=colors[results['grade']]))
        ax2.axis('off')
        
        plt.tight_layout()
        return fig


pis = propertyInvetiblityScore()
    
sample_suburb = {
        'Growth & Demand': {
            'Population Growth': 8,
            'Infrastructure Pipeline': 7,
            'Employment Diversity': 6,
            'Financial Stress Index': 5
        },
        'Yield & Cash Flow': {
            'Rental Yield': 6,
            'Vacancy Rate': 7,
            'Days on Market': 5
        },
        'Risk & Resilience': {
            'Climate Risk': 8,
            'Insurance Affordability': 6,
            'Transaction Liquidity': 7
        }
    }
    
results = pis.finalScoreCalculation(sample_suburb)
print(f"Final Results: {results}")
    
fig = pis.visualizeScore("Sample Suburb", results)
plt.savefig('investable property_score.png', dpi=300, bbox_inches='tight')
plt.show()
