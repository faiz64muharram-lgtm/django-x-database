from django.shortcuts import render ,redirect
from django.db import connection
from django.http import HttpResponse
from django.utils.html import escape





def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def dictfetchone(cursor):
    """Mengubah satu hasil query menjadi dictionary."""
    columns = [col[0] for col in cursor.description]
    row = cursor.fetchone()

    if row is None:
        return None

    return dict(zip(columns, row))



def siswa_list(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, nama, umur, tgl_lahir, status_hadir, nilai_akhir
            FROM siswa
            ORDER BY id DESC
        """)
        data_siswa = dictfetchall(cursor)

    search_text = "wonosobo"
    

    return render(request, 'list.html',{
        'keyword' : search_text,
        'data': data_siswa

    })


# inget bawah ini dari ai dan saya belum mengerti lengkapnya, nanti kita cari lagi

def siswa_detail(request, id):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT * FROM siswa
            WHERE id = %s
            """,
            [id]
        )
        siswa = dictfetchone(cursor)    

    return render(request, 'detail.html', {
        'siswa': siswa,
    })


    


def siswa_create(request):
   if request.method == 'POST':
    
        nama = request.POST.get('nama','')
        umur = request.POST.get('umur','')
        tgl_lahir = request.POST.get('tgl_lahir','')

        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO siswa (nama, umur, tgl_lahir)
                VALUES (%s, %s, %s)
                """,
                [nama, umur, tgl_lahir]
            )

        return redirect('siswa_list')

   return render(request, 'form.html')

#Ini Masih Error, nanti kita cari lagi
def siswa_update(request, id):

    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip()
        umur = request.POST.get('umur', '').strip()
        tgl_lahir = request.POST.get('tgl_lahir', '').strip()
        status_hadir = request.POST.get('status_hadir', '').strip()
        if status_hadir == 'Hadir':
            status_hadir = True
        else:
            status_hadir = False
        nilai_akhir = request.POST.get('nilai_akhir', '').replace(',', '.').strip()

        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE siswa
                SET
                    nama = %s,
                    umur = %s,
                    tgl_lahir = %s,
                    status_hadir = %s,
                    nilai_akhir = %s
                WHERE id = %s
            """, [nama, umur, tgl_lahir, status_hadir, nilai_akhir, id])

        return redirect('siswa_list')

    # GET
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, nama, umur, tgl_lahir, status_hadir, nilai_akhir
            FROM siswa
            WHERE id = %s
        """, [id])

        siswa = dictfetchone(cursor)

    return render(request, 'edit.html', {
        'siswa': siswa
    })

            
   

def siswa_delete(request, id):
    with connection.cursor() as cursor:
        cursor.execute("""DELETE FROM siswa WHERE id = %s""", [id])
        return redirect('/siswa/')

   
      

        


    



    

    
