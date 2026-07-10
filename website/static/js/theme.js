const button = document.getElementById("theme-toggle");


if(localStorage.getItem("theme") === "dark"){

    document.body.classList.add("dark-mode");

}


button.addEventListener("click",()=>{


document.body.classList.toggle("dark-mode");


if(document.body.classList.contains("dark-mode")){


localStorage.setItem("theme","dark");


}else{


localStorage.setItem("theme","light");


}


});

// Animated Counters

const counters = document.querySelectorAll(".counter");


counters.forEach(counter => {


counter.innerText = "0";


const updateCounter = () => {


const target = +counter.getAttribute(
"data-target"
);


const current = +counter.innerText;


const increment = target / 100;



if(current < target){


counter.innerText =
Math.ceil(current + increment);


setTimeout(updateCounter,20);


}
else{


counter.innerText = target + "+";


}


};


updateCounter();


});