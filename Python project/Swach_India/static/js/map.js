function initMap(){

var city = {lat:22.3072,lng:73.1812};

var map = new google.maps.Map(
document.getElementById("map"),
{
zoom:12,
center:city
});

var marker = new google.maps.Marker({
position:city,
map:map
});

}