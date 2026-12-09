<?php get_header(); ?>
<div class="page-head"><div class="wrap"><h1><?php the_title(); ?></h1></div></div>
<section><div class="wrap <?php echo gwj_is_idx_page() ? 'idx' : 'prose'; ?>"><?php while ( have_posts() ) { the_post(); the_content(); } ?></div></section>
<?php get_footer(); ?>