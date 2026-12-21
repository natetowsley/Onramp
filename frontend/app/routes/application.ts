import Route from '@ember/routing/route';

export default class ApplicationRoute extends Route {
  async model() {
    const response = await fetch('http://127.0.0.1:8000/api/health');
    return response.json();
  }
}