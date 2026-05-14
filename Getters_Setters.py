class Getter_Setter:
    def __init__(self,name,id):
        self._name=name
        self._id=id
    
    def getName(self):
        return self._name
    
    def getId(self):
        return self._id
    
    def setName(self,name):
        self._name=name
        print("Name setted for the object")
    
    def setId(self,id):
        self._id=id
        print("Id Setted for the object")
    
prop= Getter_Setter(2,"Product2")
prop.setId("1")
prop.setName("Product_1")

print("Getting properties from Getter")
print("Name: "+ prop.getId())
print("Id: "+prop.getName())
    