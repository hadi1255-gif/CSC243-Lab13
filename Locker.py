# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:02:39 2026

@author: hadic
"""

class Locker:
    def __init__(self,name, pin):
        self.name = name 
        self.__pin = pin
        self.__closed = True 
        self.__wrong = 0
    
    def get_wrong(self):
        return self.__wrong

    def is_closed(self):
        if self.__closed :
            return True 
        return False  #treu means its closed 
    
    def __stuck(self):
        if int(self.__wrong) >= 3:
            return True
        return False
    
    def is_stuck(self):
        return self.__stuck()
    
    def close(self):
        if self.is_stuck():
            print('Locker stuck')
        elif self.is_closed():
            print('Already closed')
        else :
            self.__closed = True 
            print('Closed')
    
    def set_pin(self, pin):
        if self.is_closed() :
            print('Cannot change pin')
        else :
            self.__pin = pin
            print('Pin changed.')
    
    def name_(self):
        if self.is_stuck():
            return'stuck'
        elif self.is_closed():
            return 'closed'
        else :
            return 'open'
    
    def __str__(self):
        return f'Locker {self.name}: {self.name_()}'
    
    def open(self, pin):
        if self.is_stuck():
            print('Locker stuck')
        elif not self.is_closed(): 
            print('Already open')
        elif int(pin) != int(self.__pin):
            self.__wrong +=1
            print('Wrong pin')
            if self.is_stuck():
                print('Locker stuck')
        else:
            self.__closed = False
            self.__wrong = 0
            print('open')
        
    
