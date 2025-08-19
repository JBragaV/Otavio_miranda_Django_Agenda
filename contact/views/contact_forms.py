from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from contact.forms import ContactForm
from contact.models import Contact


def create_view(request):
    form_action = reverse('contact:create')
    if request.method == 'POST':
        formulario = ContactForm(request.POST, request.FILES)
        context = {
            'form': formulario,
            'form_action': form_action
        }
        if formulario.is_valid():
            contato = formulario.save()
            # contato = formulario.save(commit=False)
            # contato.show = False
            # contato.save()
            return redirect('contact:update', contact_id=contato.pk)
        return render(request, 'contact/create.html', context=context)

    context = {
        'form': ContactForm(),
        'form_action': form_action
    }
    return render(request, 'contact/create.html', context=context)


def delete_view(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id, show=True)
    confirmation = request.POST.get('confirmation', 'no')
    if confirmation == 'yes':
        contact.delete()
        return redirect('contact:index')
    context = {
        'contact': contact,
        'confirmation': confirmation
    }
    return render(request, 'contact/contact.html', context=context)
