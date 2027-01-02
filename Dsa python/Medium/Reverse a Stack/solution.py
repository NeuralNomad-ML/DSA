class Solution:
    def reverseStack(self, st):
        # code here
        if(len(st)==0):
            return st
        top=st.pop()
        self.reverseStack(st)
        self.insertAtBottom(st,top)
    def insertAtBottom(self,st,element):
        if(len(st)==0):
            st.append(element)
            return st
        top=st.pop()
        self.insertAtBottom(st,element)
        st.append(top)
        