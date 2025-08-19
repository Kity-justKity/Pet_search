ymaps.ready(init);
var myMap, myPlacemark;

function init() {
    myMap = new ymaps.Map("map", {
        center: [55.751574, 37.573856], // Московские координаты
        zoom: 10,
        controls: ['geolocationControl', 'zoomControl', 'searchControl']
    });

    // Добавление метки
    myPlacemark = new ymaps.Placemark(myMap.getCenter(), {}, {
        preset: 'islands#icon',
        iconColor: '#0095b6'
    });
    myMap.geoObjects.add(myPlacemark);

    // Обработка клика по карте
    myMap.events.add('click', function (e) {
        var coords = e.get('coords');
        myPlacemark.geometry.setCoordinates(coords);
        document.getElementById('id_lat').value = coords[0];
        document.getElementById('id_lng').value = coords[1];
    });
}