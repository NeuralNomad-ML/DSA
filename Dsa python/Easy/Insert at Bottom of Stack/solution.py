class Solution:
    def insertAtBottom(self, st: list[int], x: int) -> list[int]:
        # code here
        if(len(st)==0):
            st.append(x)
            return st
        top=st.pop()
        self.insertAtBottom(st,x)
        st.append(top)
        return st
        