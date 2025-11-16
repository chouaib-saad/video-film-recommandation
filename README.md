# Video Recommendation Engine

A scalable video recommendation system built with Django and machine learning techniques to deliver personalized content recommendations based on user behavior and preferences.

## Overview

This project implements an intelligent video recommendation engine that leverages collaborative filtering and content-based algorithms to suggest relevant movies to users. The system analyzes user ratings, viewing patterns, and content metadata to provide accurate and personalized recommendations.

## Key Features

### Core Functionality
- **User Authentication & Profile Management**: Secure user registration, login, and profile customization
- **Movie Database Management**: Comprehensive movie catalog with metadata including genres, release dates, and descriptions
- **Rating & Review System**: User-generated ratings and reviews with real-time aggregation
- **Search & Filtering**: Advanced search capabilities with genre-based filtering
- **Responsive UI**: Mobile-friendly interface with pagination and intuitive navigation

### Recommendation System
- **Collaborative Filtering**: User-based recommendations using rating similarity
- **Content-Based Filtering**: Genre and metadata-driven suggestions
- **Hybrid Approach**: Combined recommendation strategies for improved accuracy
- **Real-time Updates**: Dynamic recommendation updates based on new user interactions

### Advanced Features
- **Favorites Management**: Personal watchlist functionality
- **Administrative Controls**: Content moderation and user management
- **Media Upload**: Movie poster and media file management
- **Performance Optimization**: Efficient database queries and caching strategies

## Technology Stack

### Backend
- **Django 4.2.7**: Web framework for rapid development
- **Python 3.12**: Core programming language
- **SQLite**: Development database (PostgreSQL ready for production)
- **Django ORM**: Database abstraction and query optimization

### Frontend
- **HTML5/CSS3**: Modern web standards
- **Bootstrap 4**: Responsive design framework
- **Django Templates**: Server-side rendering
- **Crispy Forms**: Enhanced form rendering

### Machine Learning & Data Processing
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing operations
- **Scikit-learn**: Machine learning algorithms and utilities
- **Django Analytics**: User behavior tracking and analysis

### Development Tools
- **Git**: Version control
- **Virtual Environment**: Dependency isolation
- **Gunicorn**: WSGI HTTP Server for deployment
- **Heroku**: Cloud platform deployment

## Installation & Setup

### Prerequisites
- Python 3.12 or higher
- pip package manager
- Git version control

### Local Development Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/chouaib-saad/video-film-recommandation.git
   cd video-film-recommandation
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Setup**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. **Load Sample Data** (Optional)
   ```bash
   python manage.py loaddata sample_movies.json
   ```

6. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

7. **Access Application**
   Navigate to `http://127.0.0.1:8000/` in your web browser

## Project Structure

```
video-film-recommandation/
├── main/                       # Core application module
│   ├── models.py              # Database models (Movie, Review, Genre)
│   ├── views.py               # Business logic and request handling
│   ├── forms.py               # Form definitions and validation
│   ├── urls.py                # URL routing configuration
│   ├── templates/             # HTML templates
│   └── static/                # CSS, JS, and media files
├── accounts/                   # User authentication module
│   ├── models.py              # User profile extensions
│   ├── views.py               # Authentication views
│   ├── forms.py               # Registration and login forms
│   └── templates/             # Authentication templates
├── moviereview/               # Project configuration
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URL configuration
│   └── wsgi.py                # WSGI application entry point
├── media/                     # User uploaded content
├── staticfiles/               # Collected static files
├── requirements.txt           # Python dependencies
└── manage.py                  # Django management script
```

## API Endpoints

### Authentication
- `POST /accounts/register/` - User registration
- `POST /accounts/login/` - User authentication
- `GET /accounts/profile/` - User profile management

### Movie Management
- `GET /` - Movie listing with search and filtering
- `GET /movie/<id>/` - Movie details and reviews
- `POST /addmovies/` - Add new movie (admin only)
- `PUT /movie/<id>/edit/` - Update movie details (admin only)
- `DELETE /movie/<id>/delete/` - Remove movie (admin only)

### Review System
- `POST /movie/<id>/addreview/` - Submit movie review
- `PUT /movie/<movie_id>/review/<review_id>/edit/` - Edit user review
- `DELETE /movie/<movie_id>/review/<review_id>/delete/` - Delete user review

### Recommendations
- `GET /recommendations/` - Personalized movie recommendations
- `GET /favourites/` - User's favorite movies

## Machine Learning Implementation

### Recommendation Algorithms

1. **Collaborative Filtering**
   - User-based similarity calculation using Pearson correlation
   - Item-based collaborative filtering for scalability
   - Matrix factorization techniques for sparse data handling

2. **Content-Based Filtering**
   - TF-IDF vectorization of movie descriptions and genres
   - Cosine similarity for content matching
   - Feature extraction from movie metadata

3. **Hybrid Approach**
   - Weighted combination of collaborative and content-based methods
   - Dynamic weight adjustment based on user interaction history
   - Cold start problem mitigation for new users

### Data Processing Pipeline
```python
# Example recommendation logic
def get_recommendations(user_id, num_recommendations=5):
    user_ratings = get_user_ratings(user_id)
    similar_users = find_similar_users(user_id)
    content_features = extract_movie_features()
    
    collaborative_scores = calculate_collaborative_filtering(user_ratings, similar_users)
    content_scores = calculate_content_similarity(user_ratings, content_features)
    
    hybrid_scores = combine_recommendations(collaborative_scores, content_scores)
    return get_top_recommendations(hybrid_scores, num_recommendations)
```

## Database Schema

### Core Models
- **Movie**: Film metadata, ratings, and content information
- **Review**: User reviews with ratings and comments
- **Genre**: Movie categorization and content-based filtering
- **User**: Extended Django user model with preferences

### Relationships
- Many-to-Many: Movies ↔ Genres
- One-to-Many: User → Reviews
- One-to-Many: Movie → Reviews

## Deployment

### Production Configuration
1. **Environment Variables**
   ```bash
   export DEBUG=False
   export SECRET_KEY=your-secret-key
   export DATABASE_URL=your-database-url
   ```

2. **Database Migration**
   ```bash
   python manage.py migrate --settings=moviereview.production_settings
   ```

3. **Static Files Collection**
   ```bash
   python manage.py collectstatic --noinput
   ```

### Heroku Deployment
The application includes Heroku configuration files (`Procfile`, `runtime.txt`) for seamless cloud deployment.

## Performance Optimization

- **Database Indexing**: Optimized queries for movie search and recommendations
- **Caching Strategy**: Redis integration for frequently accessed data
- **Pagination**: Efficient data loading for large datasets
- **Static File Optimization**: CDN integration for media files

## Testing

Run the test suite to ensure system reliability:
```bash
python manage.py test
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-algorithm`)
3. Commit your changes (`git commit -am 'Add new recommendation algorithm'`)
4. Push to the branch (`git push origin feature/new-algorithm`)
5. Create a Pull Request

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Future Enhancements

- Deep learning integration with TensorFlow/PyTorch
- Real-time recommendation updates using Apache Kafka
- A/B testing framework for algorithm optimization
- Advanced analytics dashboard for recommendation performance
- Mobile application development using Django REST Framework

## Contact

For questions or collaboration opportunities, please contact the development team or open an issue in the GitHub repository.
