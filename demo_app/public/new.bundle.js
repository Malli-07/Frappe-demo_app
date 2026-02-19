import { createApp } from 'vue';
import TestVue from './new.vue';
 
function setup_vue(wrapper) {
  const app = createApp(TestVue);
  // .get(0) converts jQuery object to raw DOM element
  app.mount(wrapper.get(0));
  return app;
}
 
// Attach to the global frappe object so the page script can see it
frappe.ui.setup_vue = setup_vue;
 
export default setup_vue;