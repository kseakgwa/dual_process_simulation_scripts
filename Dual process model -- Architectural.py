# -*- coding: utf-8 -*-
"""
Created on Sat Nov 22 01:12:59 2025

@author: 34346
"""
import random
print(f"boom:{1<2}")
class Mind:
    # cycle_counter=0
    
    def __init__(self, sensory_memory, working_memory,semantic_memory):
    
        self.sensory_memory=sensory_memory
        self.working_memory=working_memory
        self.semantic_memory= semantic_memory
    
    def type_2(self, run_time, subvocal_response, FOR):
        
        run_time= run_time+0.25
        
        return subvocal_response
    
    def type_1(self):
        
            
        
        content_of_semantic_memory= self.semantic_memory
        content_of_sensory_memory=self.sensory_memory
        
        unconscious_potential_reponse= content_of_working_memory[(random.randint(0,len(content_of_working_memory))-1)]
        
        # print(len(content_of_semantic_memory))
        # print(random.randint(0, len(content_of_sensory_memory)))
        self.working_memory.append(content_of_sensory_memory[random.randint(0, (len(content_of_sensory_memory))-1)])
        self.working_memory.append(content_of_semantic_memory[random.randint(0, (len(content_of_semantic_memory))-1)])
        content_of_working_memory=self.working_memory# unt 
        FOR= random.randint(1,10)
        run_time= 1                                      
        # print(len(content_o!f_semantic_memory))
        uncertainty_monitoring(run_time,content_of_working_memory )
        def uncertainty_monitoring (runtime, content_of_working_memory):
            
            
            
            
            if FOR > 5:
                
                self.type_2(subvocal_response, FOR, run_time)
                
            else:
                
                return (subvocal_response, FOR,run_time)
            
class Task:
    
    
agent= Mind([1,0], [], [10,11,12,13,14,15,16])
        
output= agent.type_1()



print(output)
