class Father:
    def property(self):
        print("Father's property")
    def business(self):
        print("Father's business")
class Son(Father):
    def study(self):
        print("Son's study")
class Daughter(Father):
    def dance(self):
        print("Daughter's dance")
class GrandChild(Son, Daughter):
    def gaming(self):
         print("GrandChild's gaming")
gc = GrandChild()
gc.property()
gc.business()
gc.study()
gc.dance()
gc.gaming()