class Voting :
    def __init__(self):
        self.__candidate = {}
        
    # add_candidate
    def add(self,name):
        self.__candidate [name]= 0
        
    # remove_candidate
    def remove(self,name):
        if name in (self.__candidate) :
            del self.__candidate[name]
        else : 
            print("Not Exist")
    
    # vote_to_candidate
    def vote (self,name) :
        if name in (self.__candidate):
            self.__candidate[name] +=1
        else : 
            print("Not Exist")
            
    # display_the_winner
    def display_winner(self):
        winner = (max(self.__candidate, key=self.__candidate.get)).capitalize()
        print (f"The Winner : {winner} ") 
    
    # display_all_data
    def display_dict(self):
        print(self.__candidate)




# ________testing___________#
# vote1 = Voting()

# vote1.add("Refaat")
# vote1.add("Ahmed")
# vote1.remove("Refaat")
# vote1.vote("Ahmed")
# vote1.display_winner()
