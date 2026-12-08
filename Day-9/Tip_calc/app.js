// DOM variables
const billInput=document.getElementById("bill-amount")
const tipPercentageInput=document.getElementById("tip-percentage")
const calculateBtn=document.getElementById("calculate-btn")
const errorMessageElement=document.getElementById("error-message")
const tipAmountElement=document.getElementById("tip-amount")
const totalBillElement=document.getElementById("total-bill")

// Event Listeners
calculateBtn.addEventListener('click',calculatorTip)

function calculatorTip(){
   const billAmount=Number(billInput.value);
   const tipPerecentage=Number(tipPercentageInput.value);

    if(billInput.value===""){
        errorMessageElement.textContent="*Please enter a bill amount"
    }else if(tipPercentageInput.value===""){
        errorMessageElement.textContent="*Please enter a tip percentage"
    }else if(billAmount<=0){
        errorMessageElement.textContent="*Bill amount must be greater than zero"
    }else if(tipPerecentage<=0){
        errorMessageElement.textContent="*Tip percentage cannot be negative and zero"
    }else{

        const tipAmount=billAmount*tipPerecentage/100
        const totalBill=billAmount+tipAmount
     
        tipAmountElement.textContent="$"+tipAmount.toFixed(2)
        totalBillElement.textContent="$"+totalBill.toFixed(2)
        errorMessageElement.textContent=""
    }

   
    
}
