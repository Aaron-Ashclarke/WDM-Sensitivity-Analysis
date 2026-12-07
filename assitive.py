import numpy as np
import itertools


weights = {
    "Ease of Use": 0.3, 
    "Range of Applications": 0.25,
    "Complexity": 0.20,
    "Durability": 0.15, 
    "Cost": 0.10,
    }

class device: 
      current_score = 0
      highest_score = 0 
      lowest_score = 10
      average_score = 0
      scores = np.array([])
      
      def __init__(self, name, raws_scores):
        self.name = name
        self.raws_scores = raws_scores

      def calculate_score(self, weights): 
        self.current_score = 0
        for category, weight in weights.items():
            raw_score = self.raws_scores.get(category)
            adjusted_score = raw_score * weight
            self.current_score += adjusted_score

        self.scores = np.append(self.scores, [self.current_score])
        self.average_score = self.scores.mean()
        self.highest_score = self.scores.max()
        self.lowest_score = self.scores.min()
        

Cable_Tongs_Raw_Scores = {
      "Ease of Use": 6, 
      "Range of Applications": 8,
      "Complexity": 10,
      "Durability": 10, 
      "Cost": 3.23,
}
Wire_Clamper_Raw_Scores = {
      "Ease of Use": 5, 
      "Range of Applications": 8,
      "Complexity": 8,
      "Durability": 9, 
      "Cost": 6.65,
}
Plug_and_Pull_Raw_Scores = {
      "Ease of Use": 9, 
      "Range of Applications": 2,
      "Complexity": 9,
      "Durability": 7, 
      "Cost": 9.9,
}
Cable_Holder_Raw_Scores = {
      "Ease of Use": 7, 
      "Range of Applications": 4,
      "Complexity": 6,
      "Durability": 6, 
      "Cost": 5.1,
}
Long_Hand_Raw_Scores = {
      "Ease of Use": 6, 
      "Range of Applications": 5,
      "Complexity": 8,
      "Durability": 4, 
      "Cost": 7,
}
Wrist_Cable_Clamp_Raw_Scores = {
      "Ease of Use": 6, 
      "Range of Applications": 7,
      "Complexity": 5,
      "Durability": 5, 
      "Cost": 3.5,
}

        

Cable_Tongs = device("Cable Tongs", Cable_Tongs_Raw_Scores)
Wire_Clamper = device("Wire Clamper", Wire_Clamper_Raw_Scores)
Plug_and_Pull = device("Plug and Pull", Plug_and_Pull_Raw_Scores)
Cable_Holder = device("Cable Holder", Cable_Holder_Raw_Scores)
Long_Hand = device("Long Hand", Long_Hand_Raw_Scores)
Wrist_Cable_Clamp = device("Wrist Cable Clamp",Wrist_Cable_Clamp_Raw_Scores)

devices = [Cable_Tongs,Wire_Clamper,Plug_and_Pull,Cable_Holder,Long_Hand,Wrist_Cable_Clamp]

def combinamute_weights():
    weight_perms = list(itertools.permutations(weights.keys(),len(weights))) #Generates a list with all permutations of the weights 
    for permuation in weight_perms: #For each permuation 
        new_weights = { #create a new dictionary with that weight 
            permuation[0]: weights.get(permuation[0])+0.05,
            permuation[1]: weights.get(permuation[1])-0.05,
            permuation[2]: weights.get(permuation[2]),
            permuation[3]: weights.get(permuation[3]),
            permuation[4]: weights.get(permuation[4]),
        } 
        get_scores(new_weights) #Get the scores with the new dicitonary 

    print("Name".ljust(18) + "Min   Avg   Max")
    for lane in devices: 
        print("{:<17} {:.2f}, {:.2f}, {:.2f} ".format(lane.name, lane.lowest_score, lane.average_score, lane.highest_score))
    
    
def get_scores(weights):
    for lane in devices:
        lane.calculate_score(weights=weights)
        


combinamute_weights()