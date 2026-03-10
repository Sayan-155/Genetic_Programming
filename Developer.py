from deap import creator
from deap import base

class Employee:
      programming_lang= set()
      def add_lang(self ,lang):
            self.programming_lang.add(lang)
            
class Developer(Employee):
      position= "Developer"
      def __init__(self):
            self.programming_lang= set()

creator.create("Developer" , base= Employee , position= "Developer")
creator.create("FitnessMax" , base= base.Fitness , weights= (-1,0,))
creator.create("FitnessMin" , base= base.Fitness , 
      weights= (1.0 , 0.2 , -0.5))
creator.create("Individual" , list , fitness= creator.FitnessMax)