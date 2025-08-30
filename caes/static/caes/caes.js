let count = 1;
document.getElementById("radio1").checked = true;

setInterval( function(){

    nextImagen();

},10000)


function nextImagen(){
    count++;
    if(count>4){
        count = 1;
    }

    document.getElementById("radio"+count).checked = true;
}