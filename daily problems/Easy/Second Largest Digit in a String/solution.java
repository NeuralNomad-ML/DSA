class Solution {
    public int secondHighest(String s) {
        int largest=-1;
        int secondL=-1;
        for(char ch : s.toCharArray()){
            if(Character.isDigit(ch)){
                int digit= ch - '0';
                if(digit>largest){
                    secondL=largest;
                    largest=digit;
                }
                else if(digit<largest && digit>secondL){
                    secondL=digit;
                }
            }
        }
        return secondL;
    }
}