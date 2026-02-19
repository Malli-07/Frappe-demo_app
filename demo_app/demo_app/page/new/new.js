// frappe.pages['new'].on_page_load = function(wrapper) {
//	var page = frappe.ui.make_app_page({
// 		parent: wrapper,
// 		title: 'VUE Page',
// 		single_column: true
// 	});
// }

frappe.pages['new'].on_page_load = function(wrapper) {
  let page = frappe.ui.make_app_page({
    parent: wrapper,
    title: 'Library User',
    single_column: true
  });
 
  // Load the Vue bundle
  load_vue_app(wrapper);
};
 
async function load_vue_app(wrapper) {
  const $container = $(wrapper).find('.layout-main-section');
  
  try {
    
    await frappe.require('new.bundle.js');
    
    
    $container.empty();
    
    
    frappe.test_vue_instance = frappe.ui.setup_vue($container);
    
  } catch (e) {
    console.error("Failed to load Vue bundle:", e);
    $container.html('<div class="text-danger">Error loading Vue app. Check console.</div>');
  }
}
