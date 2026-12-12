const listMovies = document.querySelector('#list_movies');

fetch('https://swapi-api.hbtn.io/api/films/?format=json')
  .then(function (response) {
    return response.json();
  })
  .then(function (data) {
    for (const movie of data.results) {
      const item = document.createElement('li');
      item.textContent = movie.title;
      listMovies.appendChild(item);
    }
  });
