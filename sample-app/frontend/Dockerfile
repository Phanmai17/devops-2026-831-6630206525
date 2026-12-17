FROM php:8.2-apache

# Configure Apache
RUN a2enmod rewrite

# Set environment variables
ENV BACKEND_URL=http://backend:8080

# Copy application source code
COPY src/ /var/www/html/

# Permissions
RUN chown -R www-data:www-data /var/www/html

EXPOSE 80

CMD ["apache2-foreground"]
