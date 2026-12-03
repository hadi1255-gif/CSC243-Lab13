# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 19:08:49 2026

@author: hadic
"""

class Garage:
    def __init__(self, name,cars):
        self.name = name
        self.__cars = cars
        self.__moves = 0
        self.__open = False
        
    def get_cars(self):
        return self.__cars
    
    def get_moves(self):
        return self.__moves
    def is_open(self):
        if self.__open :
            return True #true its open
        return False
    
    def is_open_status(self):
        if self.is_open():
            return 'open'
        return 'closed'
    
    def open_door(self):
        if self.is_open():
            print('Already open')
        else:
            self.__open = True
            print('Door open')
            
    def close_door(self):
        if not self.__open:
            print('Already closed')
        else:
            self.__open = False 
            print('Door closed')
            
    def __str__(self):
        return f'Garage {self.name}: {self.__cars} cars, {self.is_open_status()}'
    
    def __door_ok(self):
        if self.is_open():
            return True
        return False 
    
    def __space_ok(self,n):
        if int(self.__cars) + n > 6:
            return False
        return True
    
    
    def __ready_in(self, n):
        if self.__door_ok() and self.__space_ok(n):
            return True
        return False 
    
    def can_enter(self, n):
        if self.__ready_in(n):
            return True 
        return False
    
    def __cars_ok(self, n):
        if n > int(self.__cars)  :
            return False
        return True
        
    def enter(self,n):
        if n == 0 :
            print('Invalid number')
        
        elif not self.is_open():
            print('Door closed')
            
        elif not self.__space_ok(n):
            print('Garage full')
            
        else :
            self.__cars += n
            self.__moves += 1
            print(f'In: {n} cars')
            
    def leave(self,n):
        if n == 0 :
            print('Invalid number')
        
        elif not self.is_open():
            print('Door closed')
            
        elif not self.__cars_ok(n):
            print('Not enough cars')
            
        else :
            self.__cars -= n
            self.__moves += 1
            print(f'Out: {n} cars')
            


            
            
        
            
            
            
            
            
        
        

         
        