Kookschrift, in numbers.

15,000
Users on Lisanne de Groot's recipe platform, built with Lovable and Supabase, where home cooks share recipes, save favourites and plan weekly menus. Most of them came through Instagram.

Eleven seconds
How long a recipe page took to load on a 4G connection. Most mobile visitors left before it finished.

6 MB
The size of each recipe photo uploaded from a phone, served at full size even in thumbnail grids.

Three chart libraries
Plus a rich text editor, shipped on every page, though only the menu planner and the recipe editor used them.

Three extra requests per card
Author, like count and saved status, fetched separately for every recipe card, after the list loaded all recipes with all columns and filtered in the browser. And no index on user_id for favourites.

7 business days, €2,600
The LaunchStudio fix: image resizing on upload with thumbnail, medium and large variants, existing photos converted and served through a CDN with lazy loading. Heavy libraries loaded only where needed, with one chart library replacing the other two. A database view returning only card fields, with author names, like counts and saved status in one paginated query. Indexes for favourites, likes and recipe filters, and full-text search.

1.5 seconds
Recipe page load time on 4G now. The list page loads in under a second.

Two months
Until Lisanne's app store ratings recovered. Mobile bounce rate dropped noticeably, and average session length went up.

"I thought my users needed better recipes. They actually needed pages that loaded before they lost interest." - Lisanne de Groot

How long does your app take on a phone, on 4G?

https://launchstudio.eu/en/blog/why-is-my-ai-built-app-slow

#Performance #WebVitals #Lovable #Supabase #AIFounder #LaunchStudio #Manifera
