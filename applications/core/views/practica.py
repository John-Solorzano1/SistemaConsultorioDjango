class HabilidadListView(PermissionMixin, ListViewMixin , ListView):
    model = Habilidad
    template_name = 'habilidades/list.html'
    permission_Required = 'app.view_habilidad'
    context_objetc_name = 'habilidades'
    
    def get_queryset(self):
        q = self.request.Get.get('q')
        self.query = Q()
         if q:
             self.query.add(Q(nombre__icontains=q),Q.OR)
        return self.model.objects.filter(self.query).order_by('id')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['create_url'] = reverse_lazy('app:hanilidad_create')
        return context
             
class HablidadCreateView(PermissionMixin, CreateViewMixin, CreateView):
    model = Habilidad
    form_class = HabilidadesForm
    template_name = 'habilidades/form.html'
    permisssion_required = 'app.add_habilidad'
    success_url = reversy_lazy('app:habilidad_list')
    
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['grabar'] = 'añadir habilidad '
        context['back_url'] = self.success_url
        context['cancelar'] = 'cancelar'
        return context
    
    def form_valid(self, form):
        response = super().form_valid(form)
        object = self.object.nombre
        messages.success(self.request, f'habilidad {object} creado exitosamente')
        return response
    
    
class HablidadUpdateView(PermissionMixin,  UpdateViewMixin, UpdateView):
    model = Habilidad
    form_class = HabilidadesForm
    template_name = 'habilidades/form.html'
    permisssion_required = 'app.change_habilidad'
    success_url = reversy_lazy('app:habilidad_list')
    
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['grabar'] = 'actualizar habilidad '
        context['back_url'] = self.success_url
        return context
    
    def form_valid(self, form):
        response = super().form_valid(form)
        object = self.object.nombre
        messages.success(self.request, f'habilidad {object} actualizado exitosamente')
        return response