<!DOCTYPE html><html <?php language_attributes(); ?>><head><meta charset="<?php bloginfo( 'charset' ); ?>"><meta name="viewport" content="width=device-width,initial-scale=1">
<?php wp_head(); ?></head><body <?php body_class( is_front_page() ? '' : 'solid-top' ); ?><?php echo is_front_page() ? '' : ' data-solid="1"'; ?>><?php wp_body_open(); ?><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="name" href="<?php echo esc_url( home_url( '/' ) ); ?>"><b>Josh Taylor</b><span>Greenville with Josh · XSell Upstate</span></a>
<nav><ul><li><a href="<?php echo esc_url( gwj_search_url() ); ?>">Search homes</a></li><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>#buying">Buying</a></li><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>#selling">Selling</a></li><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>#areas">Towns</a></li><li><a href="<?php echo esc_url( home_url( '/' ) ); ?>#faq">FAQ</a></li><li><a href="<?php echo esc_url( home_url( '/about/' ) ); ?>">About</a></li></ul></nav>
<a class="btn btn-green tel" href="tel:+18647527547">Call or text (864) 752-7547</a>
<button class="menu" aria-label="Menu">Menu</button>
</div></header><main id="main">