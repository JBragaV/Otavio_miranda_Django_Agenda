from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.urls import reverse

from contact.models import Contact
from contact.forms import ContactForm


def index(request):
    contacts = Contact.objects.filter(show=True).order_by('-id')
    paginator = Paginator(contacts, 5)
    page_number = request.GET.get('page')
    contacts = paginator.get_page(page_number)

    context = {
        'contacts': contacts
    }

    return render(request, 'contact/index.html', context=context)


def contact_view(request, contact_id):
    # contact = Contact.objects.get(pk=contact_id)
    # contact = get_object_or_404(Contact.objects.filter(pk=contact_id))
    contact = get_object_or_404(Contact, pk=contact_id, show=True)
    context = {
        'contact': contact
    }

    return render(request, 'contact/contact.html', context=context)


def search_view(request):
    search_value = request.GET.get('q', '').strip()
    print(search_value)
    if search_value == '':
        return redirect('contact:index')
    contacts = Contact.objects.filter(show=True).filter(
        Q(first_name__icontains=search_value) | Q(last_name__icontains=search_value)
    ).order_by('-id')
    context = {
        'contacts': contacts
    }

    return render(request, 'contact/index.html', context=context)


def update_view(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id, show=True)
    form_action = reverse('contact:update', args=(contact_id,))
    if request.method == 'POST':
        formulario = ContactForm(request.POST, request.FILES, instance=contact)
        context = {
            'form': formulario,
            'form_action': form_action
        }
        if formulario.is_valid():
            contact = formulario.save()
            return redirect('contact:update', contact_id=contact.pk)
        return render(request, 'contact/create.html', context=context)

    context = {
        'form': ContactForm(instance=contact),
        'form_action': form_action
    }
    return render(request, 'contact/create.html', context=context)
